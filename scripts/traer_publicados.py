"""Trae de los motores externos (canales.json → motor_externo) qué videos ya se publicaron, para el CRM y las tareas.
Si el proyecto también va a un canal espejo de este motor, espera a que la copia del espejo esté hecha
(un publicado.json haría que runner.py se saltara el espejo). Nunca borra ni reemplaza un publicado.json."""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from runner import ROOT, espejo_vale

canales = json.loads((ROOT / "canales.json").read_text())
for canal, cfg in canales.items():
    if canal.startswith("_") or not isinstance(cfg, dict) or not cfg.get("motor_externo"):
        continue
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{cfg['motor_externo']}", t], check=True)
        espejos = [m for m, v in canales.items() if not m.startswith("_") and v.get("activo") and canal in (v.get("espejo_de") or [])]
        n = 0
        for pub in sorted(Path(t).glob(f"canales/{canal}/proyectos/*/publicado.json")):
            proj = ROOT / "canales" / canal / "proyectos" / pub.parent.name
            if not (proj / "guion.json").exists() or (proj / "publicado.json").exists():
                continue
            if any(espejo_vale(canales[m], proj) and not (proj / f"publicado_{m}.json").exists() for m in espejos):
                continue
            shutil.copy(pub, proj / "publicado.json")
            n += 1
        print(f"{canal}: {n} publicados traídos de {cfg['motor_externo']}")
