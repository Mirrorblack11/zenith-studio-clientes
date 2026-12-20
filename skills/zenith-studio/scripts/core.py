"""Local installation: no overwrite of user edits; backups before replacing managed skills."""
import hashlib
import json
import os
import re
import shutil
import stat
import tempfile
import time
import uuid
import zipfile
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
HOME = Path(os.environ.get("CODEX_HOME", Path.home()/".codex")).expanduser().resolve()
DATA = HOME / "zenith-studio"
STATE = DATA / "estado.json"
CONFIG = json.loads((HERE/"kit.json").read_text("utf-8"))
SOURCES = json.loads((HERE/"fuentes.json").read_text("utf-8"))
REPO = CONFIG["repo"]
ASSET = REPO.split("/")[1] + ".zip"
CLIENT = CONFIG["canal"] == "clientes"
CASE = "zenith-motion-studio/references/caso-campera.md"


def load(file):
    return json.loads(file.read_text(encoding="utf-8"))


def version(v):
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", v):
        raise ValueError("Versión inválida")
    return tuple(map(int, v[1:].split(".")))


def state():
    if STATE.exists():
        actual = load(STATE)
        if actual["repo"] != REPO:
            raise ValueError("Hay otra edición instalada. No mezcles canales en la misma cuenta de Codex.")
        return actual
    old = HOME / "skills"
    dest = old if os.getenv("CODEX_HOME") or (old/"zenith-web-studio").exists() else Path.home()/".agents/skills"
    return {"repo":REPO, "version":"v0.0.0", "destino":str(dest), "files":{}, "extras":{}}


def linked(p):
    return p.is_symlink() or bool(getattr(p.stat(follow_symlinks=False), "st_file_attributes", 0) & 1024)


def digest(p):
    with p.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def hashes(root):
    if linked(root) or not root.is_dir():
        raise ValueError(f"No se reemplazan enlaces o archivos: {root}")
    result = {}
    for directory, dirs, files in os.walk(root):
        d = Path(directory)
        for name in dirs+files:
            if linked(d/name):
                raise ValueError(f"Enlace inesperado: {name}")
        for name in files:
            relative = (d/name).relative_to(root)
            if "__pycache__" not in relative.parts:
                result[relative.as_posix()] = digest(d/name)
    return result


def extract(archive, target):
    # Never use archive names directly without checking all components, including on Windows.
    with zipfile.ZipFile(archive) as z:
        entries = z.infolist()
        if len(entries) > 10000 or sum(x.file_size for x in entries) > 240_000_000:
            raise ValueError("Archivo demasiado grande")
        for entry in entries:
            path = PurePosixPath(entry.filename)
            if (path.is_absolute() or not path.parts or "\\" in entry.filename
                or stat.S_ISLNK(entry.external_attr >> 16)
                or any(part in ("..",".") or ":" in part or part.endswith((" ", "."))
                       or re.fullmatch(r"(con|prn|aux|nul|com\d|lpt\d)(\..*)?", part, re.I)
                       for part in path.parts)):
                raise ValueError("Ruta ZIP no permitida")
            if entry.is_dir():
                continue
            output = target.joinpath(*path.parts)
            output.parent.mkdir(parents=True, exist_ok=True)
            with z.open(entry) as src, output.open("xb") as dst:
                shutil.copyfileobj(src,dst)
    roots = list(target.iterdir())
    if len(roots)!=1 or not roots[0].is_dir():
        raise ValueError("Estructura de ZIP inesperada")
    return roots[0]


def inventory(root):
    info = load(root/"skills/zenith-studio/kit.json")
    if info["repo"] != REPO or info["canal"] != CONFIG["canal"]:
        raise ValueError("La edición no coincide")
    actual = hashes(root/"skills")
    if actual != load(root/"integridad.json"):
        raise ValueError("Archivos incompletos o modificados. Usá la descarga oficial.")
    return info


def conflicts(st):
    for name, known in {**st["files"], **st["extras"]}.items():
        target = Path(st["destino"])/name
        if not target.is_dir() or hashes(target)!=known:
            yield name


def install(root, *, extra=None, keep_case=False):
    st = state()
    dest = Path(st["destino"])
    dest.mkdir(parents=True, exist_ok=True)
    DATA.mkdir(parents=True, exist_ok=True)
    if extra:
        src = {extra:root}
        group = "extras"
        st.setdefault("revisiones", {})[extra] = next(e["sha"] for e in SOURCES["extras"] if e["name"]==extra)
    else:
        config = inventory(root)
        if version(config["version"]) < version(st["version"]):
            raise ValueError("La copia local es anterior. Usá actualizar.")
        st["version"] = config["version"]
        src = {p.name:p for p in (root/"skills").iterdir()}
        group = "files"
    with tempfile.TemporaryDirectory(prefix="zenith-",dir=dest.parent) as tmp:
        changes = []
        for name, origin in sorted(src.items()):
            if not re.fullmatch("[a-z0-9-]+", name) or not (origin/"SKILL.md").is_file():
                raise ValueError(f"Skill inválida: {name}")
            new = Path(tmp)/name
            hashes(origin)
            shutil.copytree(origin,new,ignore=shutil.ignore_patterns("__pycache__"))
            path = dest/name
            old = hashes(path) if path.exists() else None
            if path.is_symlink():
                raise ValueError(f"Se conserva el enlace {name}")
            # Preserve a pre-existing personal production note, never ship it to someone else.
            if old and name=="zenith-motion-studio" and (keep_case or st.get("nota_local")):
                rel = CASE.split("/",1)[1]
                if rel in old:
                    shutil.copyfile(path/rel,new/rel)
                    st["nota_local"] = True
            current = hashes(new)
            if old is not None and old != current and old != st[group].get(name):
                raise ValueError(f"Se detectó una edición local en {name}. Comparala y respaldala fuera de skills antes de actualizar.")
            if old != current:
                changes.append((new,path,old))
            st[group][name] = current
        backup = dest.parent/"zenith-respaldos"/(time.strftime("%Y%m%d-%H%M%S")+"-"+uuid.uuid4().hex[:8])
        done = []
        lock = DATA/"instalando.lock"
        with lock.open("x"):
            pass
        try:
            if changes and STATE.exists():
                backup.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(STATE, backup/"estado.json")
            for new, path, old in changes:
                saved = None
                if old is not None:
                    if hashes(path)!=old:
                        raise ValueError(f"Cambio concurrente: {path.name}")
                    backup.mkdir(parents=True,exist_ok=True)
                    saved = backup/path.name
                    path.rename(saved)
                done.append((path,saved,new))
                new.rename(path)
            temp = DATA/"estado.tmp"
            temp.write_text(json.dumps(st,indent=2,ensure_ascii=False),encoding="utf-8")
            temp.replace(STATE)
        except BaseException:
            for path,saved,new in reversed(done):
                if not new.exists() and path.exists():
                    path.rename(new)
                if saved:
                    saved.rename(path)
            raise
        finally:
            lock.unlink(missing_ok=True)
    print(f"{len(changes)} cambios. {len(st['files'])} skills base y {len(st['extras'])} extras administrados en {dest}.")
    if changes and backup.exists():
        print("Respaldo:",backup)
    if changes:
        print("Abrí un chat nuevo o reiniciá Codex.")
