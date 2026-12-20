"""Compare up to ten editorial hooks on a common vertical master, without publishing."""
import argparse
import csv
import hashlib
import json
import re
import subprocess as sp
import textwrap
from pathlib import Path

import imageio_ffmpeg as ff

FF = [ff.get_ffmpeg_exe(), "-hide_banner", "-nostdin", "-loglevel", "error", "-n"]


def subtitle(lines, y, seconds):
    end = f"0:00:{seconds:05.2f}"
    body = r"\N".join(lines)
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Hook,Arial,64,&H00FFFFFF,&H00FFFFFF,&H200C0C0C,&H40000000,-1,0,0,0,100,100,0,0,1,5,1,5,90,90,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
Dialogue: 0,0:00:00.00,{end},Hook,,0,0,0,,{{\\pos(540,{round(1920*y)})}}{body}
"""


def validate(plan):
    entries = plan["variantes"]
    if not 2 <= len(entries) <= 10 or entries[0]["id"] != "control":
        raise ValueError("Usá control primero y entre 2 y 10 variantes en total.")
    for key in ("texto", "id", "hipotesis"):
        values = {" ".join(row[key].lower().split()) for row in entries}
        if "" in values or len(values) != len(entries):
            raise ValueError(f"Faltan datos o se repite {key}.")
    if not (1 <= plan["segundos"] <= 5 and .22 <= plan["altura"] <= .66):
        raise ValueError("Duración 1–5 segundos y altura .22–.66.")
    for row in entries:
        if not re.fullmatch("[a-z][a-z0-9_-]{0,32}", row["id"]):
            raise ValueError("ID no válido")
        if re.search(r"[{}\\\x00-\x1f]", row["texto"]):
            raise ValueError("No se admite formato ASS en los textos")
        lines = textwrap.wrap(row["texto"], width=23, break_long_words=False)
        if len(lines) > 3 or any(len(line) > 23 for line in lines):
            raise ValueError(f"Acortá el texto de {row['id']}")
        row["lineas"] = lines


def run(src, config, dest, render):
    plan = json.loads(config.read_text(encoding="utf-8-sig"))
    validate(plan)
    if not src.is_file():
        raise ValueError("Se necesita un archivo local.")
    stream = ff.read_frames(str(src))
    try:
        meta = next(stream)
    finally:
        stream.close()
    w, h = meta["size"]
    if abs(w / h - 9/16) > .01 or w % 2 or h % 2:
        raise ValueError("Usá un máster vertical 9:16 de dimensiones pares.")
    if meta["duration"] < plan["segundos"] + .5 or meta["duration"] > 300:
        raise ValueError("El máster debe durar más que el gancho y hasta 5 minutos.")
    if meta.get("audio_codec") not in ("aac", None):
        raise ValueError("Prepará un máster con audio AAC o sin audio; no se recodifica la voz.")
    with src.open("rb") as file:
        plan["master_sha256"] = hashlib.file_digest(file, "sha256").hexdigest()
    dest.mkdir(parents=True, exist_ok=False)
    plan["variable"] = "texto inicial"
    plan["metrica"] = "reproducciones de 3 segundos / inicios comparables"
    plan["estado"] = "plan"
    report = dest / "plan.json"
    report.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    with (dest / "resultados.csv").open("x", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["version", "canal", "ventana", "inicios", "vistas_3s", "finales", "consultas", "notas"])
        for index, row in enumerate(plan["variantes"]):
            name = f"V{index:02d}_{row['id']}"
            writer.writerow([name] + [""]*7)
            (dest / f"{name}.ass").write_text(
                subtitle(row["lineas"], plan["altura"], plan["segundos"]), encoding="utf-8-sig")
    if render:
        fingerprints = set()
        for index, row in enumerate(plan["variantes"]):
            name = f"V{index:02d}_{row['id']}"
            out = dest / f"{name}.mp4"
            sp.run(FF + ["-i", str(src), "-map", "0:v:0", "-map", "0:a:0?",
                         "-vf", f"ass={name}.ass", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                         "-preset", "veryfast", "-crf", "17", "-c:a", "copy",
                         "-map_metadata", "-1", "-movflags", "+faststart", str(out)],
                   check=True, cwd=dest)
            sample = sp.check_output(FF + ["-ss", "0.4", "-i", str(out), "-frames:v", "1",
                                          "-an", "-f", "rawvideo", "-pix_fmt", "gray", "-"])
            digest = hashlib.sha256(sample).hexdigest()
            if not sample or digest in fingerprints:
                raise RuntimeError(f"Revisá las aperturas: frame vacío o repetido en {name}.")
            fingerprints.add(digest)
        plan["estado"] = "render local pendiente de revisión"
        report.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    print(len(plan["variantes"]), plan["estado"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("master", type=Path)
    ap.add_argument("brief", type=Path)
    ap.add_argument("carpeta_nueva", type=Path)
    ap.add_argument("--render", action="store_true")
    args = ap.parse_args()
    run(args.master.resolve(), args.brief, args.carpeta_nueva.resolve(), args.render)
