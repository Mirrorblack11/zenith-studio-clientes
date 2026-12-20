"""Approved releases, read-only upstream audit and opt-in dependencies."""
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import urllib.request
from pathlib import Path

from core import ASSET, CLIENT, CONFIG, HOME, REPO, SOURCES, conflicts, digest, extract, install, inventory, state, version

API = "https://api.github.com/repos/"


def remote(url, file=None):
    request = urllib.request.Request(url,headers={"User-Agent":"Zenith-Studio-Updater"})
    with urllib.request.urlopen(request,timeout=45) as stream:
        if not stream.url.startswith("https://"):
            raise ValueError("Redirección sin HTTPS")
        if file is None:
            return json.loads(stream.read(4_000_000))
        with file.open("xb") as out:
            total = 0
            while block := stream.read(1024*512):
                total += len(block)
                if total > 128_000_000:
                    raise ValueError("Descarga demasiado grande")
                out.write(block)


def gh(*args):
    if not shutil.which("gh"):
        raise ValueError("El canal privado requiere GitHub CLI y gh auth login.")
    return subprocess.check_output(["gh", *args],timeout=90)


def update(apply=False):
    st = state()
    print(f"{REPO} | Instalada: {st['version']} | Copia: {CONFIG['version']}")
    dirty = list(conflicts(st))
    if dirty:
        print("Cambios locales o faltantes:", ", ".join(dirty))
    path = REPO + "/releases/latest"
    meta = remote(API+path) if CLIENT else json.loads(gh("api","repos/"+path))
    tag = meta["tag_name"]
    newer = version(tag)>version(st["version"])
    print("Última versión aprobada:",tag, "|", "Nueva" if newer else "Sin una versión más nueva")
    if not apply or (not newer and not dirty):
        return
    if version(tag)<version(st["version"]):
        raise ValueError("No se permiten descensos de versión")
    assets = [a for a in meta["assets"] if a["name"]==ASSET]
    if len(assets)!=1:
        raise ValueError("Falta el ZIP oficial")
    expected = re.search(r"SHA256:\s*([0-9a-f]{64})\b",meta.get("body") or "")
    if not expected or assets[0].get("digest") not in (None,"sha256:"+expected[1]):
        raise ValueError("El control de integridad de la versión no coincide")
    with tempfile.TemporaryDirectory() as temp:
        archive = Path(temp)/ASSET
        if CLIENT:
            remote(f"https://github.com/{REPO}/releases/download/{tag}/{ASSET}",archive)
        else:
            gh("release","download",tag,"--repo",REPO,"--pattern",ASSET,"--dir",temp)
        if digest(archive) != expected[1]:
            raise ValueError("No coincide la huella del ZIP. No se instaló.")
        root = extract(archive, Path(temp)/"release")
        if inventory(root)["version"] != tag:
            raise ValueError("Versión incorrecta en el archivo")
        install(root)


def audit():
    failed = []
    for item in SOURCES["web"]+SOURCES["extras"]:
        repo = item["repo"]
        try:
            head = remote(API+repo+"/commits/HEAD")["sha"]
            if not re.fullmatch("[0-9a-f]{40}",head):
                raise ValueError("Revisión inválida")
            message = "misma revisión" if head==item["sha"] else "revisar cambios del repo; no implica un cambio de la skill"
            print(repo,item["sha"][:9],"->",head[:9],message)
            if head!=item["sha"]:
                print(f"https://github.com/{repo}/compare/{item['sha']}...{head}")
        except (OSError,ValueError,KeyError) as exc:
            print(repo,"sin verificar:",exc)
            failed.append(repo)
    if failed:
        raise ValueError("Faltó verificar al menos una fuente. No se instaló nada.")


def extras(names):
    allowed = {e["name"]:e for e in SOURCES["extras"]}
    if names==["todos"]:
        names = list(allowed)
    if not names or not set(names)<=allowed.keys():
        raise ValueError("Elegí uno o varios de: "+", ".join(allowed))
    for name in names:
        item = allowed[name]
        st = state()
        local = Path(st["destino"])/name
        if name not in st["extras"] and any((p/name).exists() for p in
                (HOME/"skills",Path.home()/".agents/skills",local.parent)):
            print(name,"ya existe y se conserva. No administrado.")
            continue
        if name in st["extras"] and name not in list(conflicts(st)) and st.get("revisiones",{}).get(name)==item["sha"]:
            print(name, "instalada; misma revisión")
            continue
        with tempfile.TemporaryDirectory() as temp:
            z = Path(temp)/"skill.zip"
            remote(f"https://codeload.github.com/{item['repo']}/zip/{item['sha']}",z)
            root = extract(z,Path(temp)/"ext")
            skill = root/item["path"]
            if blob((skill/"SKILL.md").read_bytes())!=item["blob"]:
                raise ValueError(f"Guía distinta de la revisada: {name}")
            with tempfile.TemporaryDirectory() as stage:
                out = Path(stage)/name
                shutil.copytree(skill,out,ignore=shutil.ignore_patterns(".git*",".env*","node_modules","*.skill","*.mp4"))
                if (root/"LICENSE").is_file() and not (out/"LICENSE").exists():
                    shutil.copyfile(root/"LICENSE",out/"LICENSE")
                install(out,extra=name)


def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data,usedforsecurity=False).hexdigest()
