"""Compare local instrumental cues with a fixed cut, without uploading the audio."""
import argparse
import json
from pathlib import Path
import subprocess
import numpy as np

RATE = 12000
FPS = 100
HOP = RATE // FPS
WIDTH = 512


def attacks(path, ffmpeg, seconds):
    if not path.is_file() or path.suffix.lower() not in {".wav", ".flac", ".mp3", ".m4a", ".ogg", ".aac"}:
        raise ValueError("Usá un archivo de audio local")
    cmd = [ffmpeg, "-v", "error", "-nostdin", "-protocol_whitelist", "file,pipe",
           "-i", str(path.resolve()), "-vn", "-t", str(seconds), "-ac", "1",
           "-ar", str(RATE), "-f", "f32le", "pipe:1"]
    data = np.frombuffer(subprocess.check_output(cmd, timeout=90), dtype="<f4")
    frames = len(data) // HOP
    if frames < 30 or not np.all(np.isfinite(data)):
        raise ValueError("Audio demasiado breve o inválido")
    padded = np.pad(data, WIDTH // 2)
    windows = np.lib.stride_tricks.sliding_window_view(padded, WIDTH)[::HOP][:frames]
    window = np.hanning(WIDTH).astype("f")
    spec = np.abs(np.fft.rfft(windows * window, axis=-1))[:, 2:190]
    # Positive spectral flux. Pick separated, relatively strong transients.
    logmag = np.log1p(spec / max(float(spec.max()) * .005, 1e-7))
    flux = np.maximum(np.diff(logmag, axis=0, prepend=0), 0).sum(axis=1)
    cut = max(np.quantile(flux, .86), .16 * np.quantile(flux, .995), 1e-6)
    masked = np.zeros(frames, dtype=bool)
    peaks = []
    for t in np.argsort(-flux):
        if flux[t] < cut:
            break
        if not masked[t]:
            peaks.append(int(t))
            masked[max(0, t-12):t+13] = True
    return frames, np.array(sorted(peaks), dtype=int)


def score(n, peaks, marks, length, fixed, tolerance):
    if n < length:
        raise ValueError("La pista no cubre el tramo completo")
    if not len(peaks):
        raise ValueError("No se detectaron ataques claros; revisar a oído")
    starts = np.arange(n-length+1) if fixed is None else np.array([fixed])
    if starts[0] < 0 or starts[0]+length > n:
        raise ValueError("El fragmento pedido no entra en la pista")
    hits, error = np.zeros(len(starts), int), np.zeros(len(starts), float)
    for mark in marks:
        # Peaks outside the chosen audio excerpt cannot count.
        q = starts + mark
        ix = np.searchsorted(peaks, q)
        left, right = peaks[np.maximum(0, ix-1)], peaks[np.minimum(ix, len(peaks)-1)]
        def distance(hit):
            return np.where((hit >= starts) & (hit < starts+length), abs(q-hit), 999)
        diff = np.minimum(distance(left), distance(right))
        hits += diff <= tolerance
        error += np.minimum(diff, 3*tolerance)
    best = np.lexsort((starts, error, -hits))[0]
    start = int(starts[best])
    segment = peaks[(peaks >= start) & (peaks < start+length)] - start
    offsets = [int(10*(segment[np.argmin(abs(segment-m))]-m)) for m in marks] if len(segment) else []
    return dict(start_s=start/FPS, hits=int(hits[best]), anchors=len(marks), offsets_ms=offsets,
                mean_capped_ms=round(float(error[best])*10/len(marks), 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("tracks", nargs="+", type=Path)
    ap.add_argument("--ffmpeg", default="ffmpeg")
    ap.add_argument("--seconds", required=True, type=float)
    ap.add_argument("--marks", required=True, help="segundos relativos, separados por comas")
    ap.add_argument("--fixed", type=float, help="evaluar sin optimizar el inicio, en segundos")
    ap.add_argument("--scan", type=float, default=60)
    ap.add_argument("--tolerance-ms", type=int, default=40)
    args = ap.parse_args()
    if not (.3 <= args.seconds <= args.scan <= 180 and 10 <= args.tolerance_ms <= 200):
        ap.error("Revisá duración, ventana de análisis y tolerancia")
    marks = sorted(set(round(float(x)*FPS) for x in args.marks.split(",")))
    length = round(args.seconds * FPS)
    if not 1 <= len(marks) <= 80 or marks[0] < 0 or marks[-1] >= length:
        ap.error("Las marcas deben quedar dentro del tramo")
    fixed = None if args.fixed is None else round(args.fixed*FPS)
    results, skipped = [], []
    for path in args.tracks:
        try:
            n, peaks = attacks(path, args.ffmpeg, args.scan)
            row = score(n, peaks, marks, length, fixed, round(args.tolerance_ms/10))
            results.append(dict(file=str(path), **row))
        except (ValueError, subprocess.SubprocessError) as exc:
            skipped.append(dict(file=str(path), reason=str(exc)))
    results.sort(key=lambda x: (-x["hits"], x["mean_capped_ms"]))
    print(json.dumps(dict(marks_s=[m/FPS for m in marks], tolerance_ms=10*round(args.tolerance_ms/10),
                          results=results, skipped=skipped), indent=2))
    if not results:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

