# Ruta de 13 motores

> Mantenido por la skill `directora-proyecto`. Registro de hechos verificables (repos, canales, fecha); nunca decisiones nuevas sin orden del Fundador.

## Motor base (actual)
- **Repo:** [`daviddiazosorio73-debug/canales-agent`](https://github.com/daviddiazosorio73-debug/canales-agent)
- **Canales que sigue sirviendo** (`canales.json`): top10-redes, cryptuline, nutricion-andreia, spri, dadios7, parachique, imex, brycto, pentagono, inicmes, inmodad, blueocean, llgo, metavirtualizer.
- **Prioridad de subida** (CLAUDE.md): 1 Escuela Sabática ES/PT · 2 Top 10 · 3 MayorDom · 4 Cryptuline · 5 SPRI · 6 Nutrición de Andreia.

## Motores separados

### 1. Motor Escuela Sabática — separado 14-dic-2026
- **Repo:** [`daviddiazosorio73-debug/motor-escuela-sabatica`](https://github.com/daviddiazosorio73-debug/motor-escuela-sabatica)
- **Canales:** `escuela-sabatica-es`, `escola-sabatina-pt`.
- **Cómo se separó:** `scripts/separar_motor.py` (comando de ejemplo de su propio docstring) con workflows `producir, latido, validar, vigia-semana, leccion-semanal, verificar-tokens, diagnostico` y skills `youtube-agent-skill, director-canales, director-motores, control-calidad`.
- **Estado:** contenido subido al repo nuevo (main).
  1. ✅ **Proyecto de Google Cloud propio** (`motor-escuela-sabatica`), YouTube Data API v3 + Analytics activadas, pantalla de consentimiento en **Producción** (14-dic-2026). Nota: el cliente OAuth terminó siendo tipo **«Aplicación web»** (no «de escritorio» como en otros motores), porque el redirect del OAuth Playground (`https://developers.google.com/oauthplayground`) solo se puede registrar en ese tipo. Branding del consentimiento: `docs/escuela/` en `canales-agent` (GitHub Pages), sin logo (evita pedir verificación).
  2. ✅ **Llaves de los 2 canales**, sacadas en OAuth Playground y guardadas como secretos de `motor-escuela-sabatica`: `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `REFRESH_TOKEN_ES_SABATICA`, `REFRESH_TOKEN_PT_SABATINA`. Verificadas con `diagnostico.yml` (14-dic-2026): ES → «Maestro DD Escuela Sabática» OK · PT → «A Escola Sabatina» OK (el primer intento de PT había quedado con la llave de ES por error de canal en el selector de Google; se corrigió y se reverificó).
  3. ⬜ Instalar la app de GitHub de Claude en este repo (si corresponde; no bloquea las corridas de GitHub Actions).
  4. ✅ **Corte hecho (14-dic-2026, autorizado por el Fundador):** `escuela-sabatica-es` y `escola-sabatina-pt` quedaron `activo: false` en `canales-agent/canales.json`; en `motor-escuela-sabatica/canales.json` ya estaban `activo: true` desde la separación. Los 7 workflows del repo nuevo están `active` en GitHub Actions (latido cada 20 min). Los dos canales publican desde `motor-escuela-sabatica` desde ahora.
  5. 🔄 **En curso:** vigilar 7 días con `diagnostico.yml` (hasta ~21-dic-2026) antes de separar el siguiente motor.

### 2. Motor MayorDom — separado e independiente 23-dic-2026
- **Repo:** [`daviddiazosorio73-debug/motor-mayordom`](https://github.com/daviddiazosorio73-debug/motor-mayordom), rama **master** (`main` sin uso).
- ✅ Proyecto de Google Cloud `motor-mayordom` en producción; llaves de YouTube (canal correcto + Analytics) y Meta (MayorDom, San Luis, Club Josué) verificadas el 23-dic-2026.
- ✅ Corte: apagado aquí, historial y 7 Reels pendientes trasladados, tareas programadas apuntando al motor nuevo.
- ⬜ `VOICE_KEY` (voz clonada del video insignia): lo agrega el Fundador. ⬜ Vigilar 7 días (hasta el 30-dic-2026).

### Resto (11 motores)
Sin separar todavía; sin orden ni fecha decidida por el Fundador. Siguen activos en el motor base (`canales-agent`) con su prioridad normal.

## Decisiones pendientes del Fundador
- Orden y agrupación de los 11 motores restantes.
- Confirmar activación del Motor Escuela Sabática (pasos de arriba).
