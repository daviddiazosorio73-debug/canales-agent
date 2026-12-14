# Ruta de 13 motores

> Mantenido por la skill `directora-proyecto`. Registro de hechos verificables (repos, canales, fecha); nunca decisiones nuevas sin orden del Fundador.

## Motor base (actual)
- **Repo:** [`daviddiazosorio73-debug/canales-agent`](https://github.com/daviddiazosorio73-debug/canales-agent)
- **Canales que sigue sirviendo** (`canales.json`): mayordom, top10-redes, cryptuline, nutricion-andreia, spri, dadios7, parachique, imex, brycto, pentagono, inicmes, inmodad, blueocean, llgo, metavirtualizer.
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
  4. ⬜ **Pendiente — el corte real:** apagar `escuela-sabatica-es` y `escola-sabatina-pt` en `canales-agent/canales.json` y encenderlos en `motor-escuela-sabatica/canales.json` **en la misma hora** (nunca los dos motores subiendo el mismo canal). Hasta que esto pase, siguen activos y publicando desde `canales-agent`. Requiere confirmación expresa del Fundador antes de ejecutarlo (toca canales en producción).
  5. ⬜ Vigilar 7 días con `diagnostico.yml` antes del siguiente motor.

### Resto (12 motores)
Sin separar todavía; sin orden ni fecha decidida por el Fundador. Siguen activos en el motor base (`canales-agent`) con su prioridad normal.

## Decisiones pendientes del Fundador
- Orden y agrupación de los 12 motores restantes.
- Confirmar activación del Motor Escuela Sabática (pasos de arriba).
