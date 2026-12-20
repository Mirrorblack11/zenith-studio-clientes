"""Zenith Studio | Codex user-level kit. No paid generation."""
import argparse
import json
import os
import shutil
import subprocess as sp
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import CONFIG, HERE, HOME, ROOT, SOURCES, conflicts, install, inventory, state
from canales import audit, extras, update

RUNTIME = HOME/"tools/zenith-motion-v2"
PYTHON = RUNTIME/("Scripts/python.exe" if os.name=="nt" else "bin/python")
PROVIDERS = SOURCES["mcp"]


def media():
    if sys.version_info[:2] != (3,12) and not PYTHON.exists():
        raise ValueError("Para crear el entorno de video usá Python 3.12.")
    st = state()
    scripts = Path(st["destino"])/"zenith-motion-studio/scripts"
    if "zenith-motion-studio" not in st["files"] or "zenith-motion-studio" in conflicts(st):
        raise ValueError("Instalá o revisá la skill de video primero.")
    if not PYTHON.exists():
        sp.run([sys.executable,"-m","venv",str(RUNTIME)],check=True)
    sp.run([str(PYTHON),"-m","pip","install","--only-binary=:all:","-r",str(scripts/"requirements.txt")],check=True)
    sp.run([str(PYTHON),"-B",str(scripts/"rotoscopia.py"),"--descargar-modelo"],check=True)
    print("Entorno local:", PYTHON)


def mcp_config():
    if not shutil.which("codex"):
        return None
    result = sp.run(["codex","mcp","list","--json"],capture_output=True,timeout=30)
    if result.returncode:
        raise ValueError("No se pudo comprobar la configuración MCP. No se modificó.")
    rows = json.loads(result.stdout)
    return {x["name"]:x for x in rows}


def provider_status(config, name):
    for key,row in config.items():
        url = (row.get("transport") or {}).get("url") or row.get("url") or ""
        if url.rstrip("/")==PROVIDERS[name]:
            return key,"oficial" if row.get("enabled",True) else "deshabilitado"
    return name,"ocupado" if name in config else "no registrado en CLI"


def connect(names):
    if names==["todos"]:
        names = list(PROVIDERS)
    if not names or not set(names)<=PROVIDERS.keys():
        raise ValueError("Usá conectar suno, conectar elevenlabs o conectar todos")
    cfg = mcp_config()
    if cfg is None:
        print("Sin CLI. En Codex > MCP agregá servidor HTTP y autorizá con tu cuenta:")
        for name in names:
            print(name,PROVIDERS[name])
        return
    for name in names:
        key,status = provider_status(cfg,name)
        if status in ("ocupado","deshabilitado") or key!=name:
            print(name,": se mantiene la configuración existente, revisala manualmente.")
            continue
        if status=="oficial":
            print(name,": se solicitará inicio de sesión para este usuario.")
            sp.run(["codex","mcp","login",name],check=True)
        else:
            sp.run(["codex","mcp","add",name,"--url",PROVIDERS[name]],check=True)
            print("Si no se abrió la autorización, ejecutá: codex mcp login",name)
    print("Comprobá los permisos con una consulta de solo lectura. No se generó contenido.")


def doctor():
    st = state()
    print(CONFIG["repo"],"instalada",st["version"],"base",len(st["files"]),"complementos",len(st["extras"]))
    print("Destino:",st["destino"])
    print("Cambios locales:",list(conflicts(st)) or "ninguno en archivos administrados")
    for item in SOURCES["extras"]:
        name = item["name"]
        installed = st.get("revisiones",{}).get(name)
        if installed:
            status = "revisión fijada" if installed==item["sha"] else "actualización disponible"
        else:
            found = any((base/name/"SKILL.md").is_file() for base in
                        (HOME/"skills",Path.home()/".agents/skills",Path(st["destino"])))
            status = "externa, no administrada" if found else "opcional, no instalada"
        print(name,status)
    for name in ("node","codex","gh"):
        print(name, "disponible" if shutil.which(name) else "no detectado en PATH")
    if PYTHON.exists():
        sp.run([str(PYTHON),"-B","-c",
                "import numpy,onnxruntime,imageio_ffmpeg as f;print('FFmpeg',f.get_ffmpeg_version(),'ONNX',onnxruntime.__version__)"],check=True)
    else:
        print("Entorno de video opcional no instalado.")
    from core import digest
    model = Path.home()/".cache/zenith-studio/u2netp.onnx"
    print("Recorte:", "modelo verificado" if model.is_file() and digest(model)=="309c8469258dda742793dce0ebea8e6dd393174f89934733ecc8b14c76f4ddd8" else "modelo pendiente")
    cfg = mcp_config()
    for name in PROVIDERS:
        print(name,provider_status(cfg,name)[1] if cfg is not None else "sin CLI")
    print("Los plugins de la app pueden funcionar sin registro CLI. Registro no equivale a OAuth autorizado.")


def menu():
    print("Zenith Studio |",CONFIG["canal"],CONFIG["version"])
    print("1 Instalar base local   2 Ver si hay actualización   3 Descargar e instalar actualización")
    print("4 Diagnóstico   5 Entorno video (PyPI y modelo)   6 Conectar Suno   7 Conectar ElevenLabs")
    print("8 Instalar complementos de terceros (6 repos)   9 Revisar fuentes   0 Salir")
    choice=input("Elegí una opción: ").strip()
    return {"1":"instalar","2":"verificar","3":"actualizar","4":"doctor","5":"video",
            "6":"conectar suno","7":"conectar elevenlabs","8":"extras todos","9":"fuentes"}.get(choice,"").split()


def main(args):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("accion",choices=["instalar","integridad","verificar","actualizar","doctor","fuentes","video","extras","conectar"])
    ap.add_argument("nombres",nargs="*")
    ap.add_argument("--preservar-caso", action="store_true", help="Conservar la guía personal de la campera preexistente.")
    opts = ap.parse_args(args)
    op = opts.accion
    if op=="instalar":
        install(ROOT,keep_case=opts.preservar_caso)
    elif op=="integridad":
        print(inventory(ROOT),"inventario válido")
    elif op=="verificar":
        update()
    elif op=="actualizar":
        update(True)
    elif op=="doctor":
        doctor()
    elif op=="fuentes":
        audit()
    elif op=="video":
        media()
    elif op=="extras":
        extras(opts.nombres)
    elif op=="conectar":
        connect(opts.nombres)


if __name__=="__main__":
    try:
        if sys.argv[1:]:
            main(sys.argv[1:])
        else:
            while selection := menu():
                main(selection)
    except (OSError,ValueError,KeyError,sp.SubprocessError,RuntimeError) as error:
        print("No se completó:",error,file=sys.stderr)
        sys.exit(1)
