"""Extract a local, silent video layer with alpha plus a separate matte."""
import argparse
import hashlib
import json
import subprocess as sp
import urllib.request
from pathlib import Path

import imageio_ffmpeg as ff
import numpy as np
import onnxruntime as ort

URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2netp.onnx"
SHA = "309c8469258dda742793dce0ebea8e6dd393174f89934733ecc8b14c76f4ddd8"
DEFAULT = Path.home() / ".cache" / "zenith-studio" / "u2netp.onnx"
S = 320
FF = [ff.get_ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-nostdin", "-n"]


def check_model(path, fetch):
    if fetch and not path.exists():
        with urllib.request.urlopen(URL, timeout=60) as response:
            data = response.read(8_000_000)
        if hashlib.sha256(data).hexdigest() != SHA:
            raise SystemExit("Descarga no verificada. No se guardó el modelo.")
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as out:
            out.write(data)
    if not path.is_file():
        raise SystemExit("Falta el modelo. Revisá el origen y usá --descargar-modelo una vez.")
    with path.open("rb") as file:
        if hashlib.file_digest(file, "sha256").hexdigest() != SHA:
            raise SystemExit("El modelo no coincide con la versión verificada; no se ejecutará.")


def infer(session, tensor_name, output, frame):
    rgb = frame.astype(np.float32) / max(1, int(frame.max()))
    rgb -= np.array([.485, .456, .406], np.float32)
    rgb /= np.array([.229, .224, .225], np.float32)
    mask = session.run([output], {tensor_name: rgb.transpose(2, 0, 1)[None]})[0][0, 0]
    # Avoid amplifying near-uniform background noise in empty frames.
    if float(mask.max()) < .15 or np.ptp(mask) < .01:
        return np.zeros_like(mask)
    return (mask - mask.min()) / np.ptp(mask)


def extract(src, out, model, fps, smoothing):
    stream = ff.read_frames(str(src))
    try:
        w, h = next(stream)["size"]
    finally:
        stream.close()
    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    sess = ort.InferenceSession(str(model), options, providers=["CPUExecutionProvider"])
    input_name, output_name = sess.get_inputs()[0].name, sess.get_outputs()[0].name
    out.mkdir(parents=True, exist_ok=False)
    matte = out / "mascara.mkv"
    rate = str(fps)
    decode = FF + ["-i", str(src), "-map", "0:v:0", "-an", "-vf",
                   f"fps={rate},scale={S}:{S}:flags=lanczos", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    encode = FF + ["-f", "rawvideo", "-pixel_format", "gray", "-video_size", f"{S}x{S}",
                   "-framerate", rate, "-i", "-", "-c:v", "ffv1", str(matte)]
    prev = old = None
    alerts = []
    n = 0
    with sp.Popen(decode, stdout=sp.PIPE) as reader, sp.Popen(encode, stdin=sp.PIPE) as writer:
        try:
            while True:
                raw = reader.stdout.read(S*S*3)
                if not raw:
                    break
                if len(raw) != S*S*3:
                    raise RuntimeError("Frame incompleto")
                frame = np.frombuffer(raw, np.uint8).reshape(S, S, 3)
                mask = infer(sess, input_name, output_name, frame)
                if prev is not None:
                    delta = np.abs(frame.astype(np.int16) - old).mean(axis=2)
                    if delta.mean() < 26:
                        # Smooth only static pixels, never blend across a scene cut.
                        stable = (delta < 12) & (np.abs(mask - prev) < .22)
                        mask[stable] += smoothing * (prev[stable] - mask[stable])
                coverage = float((mask > .5).mean())
                if coverage < .005 or coverage > .98:
                    alerts.append(n)
                writer.stdin.write(np.rint(mask * 255).astype(np.uint8).tobytes())
                old, prev = frame, mask
                n += 1
        finally:
            reader.stdout.close()
            writer.stdin.close()
        if reader.wait() or writer.wait() or not n:
            raise RuntimeError("Revisá el video de entrada o la disponibilidad de FFmpeg.")
    if len(alerts) == n:
        raise RuntimeError("No se pudo aislar el sujeto. Revisá la máscara antes de usarla.")
    graph = (f"[0:v]fps={rate},format=yuv444p[v];[1:v]scale={w}:{h}:flags=bicubic,"
             "format=gray[m];[v][m]alphamerge=shortest=1,format=yuva444p10le[o]")
    sp.run(FF + ["-i", str(src), "-i", str(matte), "-filter_complex", graph, "-map", "[o]",
                 "-an", "-c:v", "prores_ks", "-profile:v", "4", "-alpha_bits", "16",
                 str(out / "recorte.mov")], check=True)
    report = {"frames": n, "fps": fps, "size": [w, h], "revisar_frames": alerts,
              "matte": [S, S], "audio": False, "modelo": SHA}
    (out / "revision.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"{n} cuadros. {len(alerts)} con cobertura extrema. Revisá bordes y movimiento.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", nargs="?", type=Path)
    parser.add_argument("destino", nargs="?", type=Path)
    parser.add_argument("--modelo", type=Path, default=DEFAULT)
    parser.add_argument("--descargar-modelo", action="store_true")
    parser.add_argument("--fps", type=int, choices=range(1, 61), default=30)
    parser.add_argument("--suavizado", type=float, default=.28)
    a = parser.parse_args()
    if not 0 <= a.suavizado <= .7:
        parser.error("Suavizado: entre 0 y 0.7")
    check_model(a.modelo, a.descargar_modelo)
    if a.video or a.destino:
        if not a.video or not a.video.is_file() or not a.destino:
            parser.error("Indicá un video local y una carpeta nueva.")
        extract(a.video.resolve(), a.destino.resolve(), a.modelo, a.fps, a.suavizado)
    elif not a.descargar_modelo:
        parser.error("Falta video y destino.")
    else:
        print("Modelo verificado.")
