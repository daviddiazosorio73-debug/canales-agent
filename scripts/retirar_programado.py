"""Tras subir una versión corregida de un video ya programado, quita la programación del video viejo.

Uso: python retirar_programado.py <proyecto_dir> --canal <canal>
Lee "reemplaza_video_id" del guion. Si ese video sigue privado y programado (publishAt), le quita la hora:
queda PRIVADO y sin publicar (no se borra; se puede volver a programar con fijar_hora.py).
Si ya se publicó, no lo toca y avisa. Escribe reemplazo.json junto al guion.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from upload import service  # noqa: E402

proj = Path(sys.argv[1])
canal = sys.argv[sys.argv.index("--canal") + 1]
g = json.loads((proj / "guion.json").read_text())
vid = g.get("reemplaza_video_id")
if not vid:
    sys.exit(0)
yt = service(canal)
items = yt.videos().list(part="status", id=vid).execute().get("items") or []
if not items:
    print(f"AVISO: el video {vid} no existe en {canal}")
    sys.exit(0)
st = items[0]["status"]
res = {"video_viejo": vid, "antes": st}
if st.get("privacyStatus") != "private":
    res["resultado"] = "no tocado: ya no es privado"
    print(f"AVISO: {vid} ya está {st.get('privacyStatus')}; no se toca")
else:
    # publishAt hay que mandarlo explícito en null: si se omite, YouTube conserva la hora (visto el 31-dic-2026)
    body = {"id": vid, "status": {"privacyStatus": "private", "publishAt": None,
                                  "selfDeclaredMadeForKids": st.get("selfDeclaredMadeForKids", False)}}
    if "containsSyntheticMedia" in st:
        body["status"]["containsSyntheticMedia"] = st["containsSyntheticMedia"]
    r = yt.videos().update(part="status", body=body).execute()
    st2 = yt.videos().list(part="status", id=vid).execute()["items"][0]["status"]
    res["despues"] = st2
    print(f"{vid}: {st2.get('privacyStatus')}, publishAt={st2.get('publishAt')}")
    if st2.get("publishAt"):
        res["resultado"] = "FALLO: sigue programado"
        (proj / "reemplazo.json").write_text(json.dumps(res, ensure_ascii=False, indent=2))
        sys.exit(f"ERROR: {vid} sigue programado para {st2['publishAt']}")
    res["resultado"] = "privado sin programar"
(proj / "reemplazo.json").write_text(json.dumps(res, ensure_ascii=False, indent=2))
