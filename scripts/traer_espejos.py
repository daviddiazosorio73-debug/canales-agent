"""Alimenta los canales espejo de este motor (p. ej. IASD Parachique) con los guiones de canales que ya tienen motor propio
(canales.json → motor_externo). Solo lee el repositorio público del otro motor y copia guiones: nunca copia un publicado.json,
nunca sube al canal de origen y no escribe nada en el otro motor. Ignora lo que ya pasó hace más de 1 día."""
import json
import shutil
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

from runner import ROOT, espejo_vale

canales = json.loads((ROOT / "canales.json").read_text())
minimo = (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%Y-%m-%d")
for canal, cfg in canales.items():
    if canal.startswith("_") or not isinstance(cfg, dict) or not cfg.get("motor_externo"):
        continue
    espejos = [v for m, v in canales.items() if not m.startswith("_") and isinstance(v, dict) and v.get("activo")
               and canal in (v.get("espejo_de") or [])]
    if not espejos:
        continue
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{cfg['motor_externo']}", t], check=True)
        n = 0
        for gj in sorted(Path(t).glob(f"canales/{canal}/proyectos/*/guion.json")):
            destino = ROOT / "canales" / canal / "proyectos" / gj.parent.name
            if gj.parent.name[:10] < minimo or destino.exists() or not any(espejo_vale(v, gj.parent) for v in espejos):
                continue
            destino.mkdir(parents=True)
            shutil.copy(gj, destino / "guion.json")
            if (gj.parent / "imagenes").is_dir():
                shutil.copytree(gj.parent / "imagenes", destino / "imagenes")
            n += 1
        print(f"{canal}: {n} guiones traídos para los espejos")
