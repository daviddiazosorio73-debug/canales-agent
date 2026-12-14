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
- **Estado:** contenido subido al repo nuevo (main). **Pendiente del Fundador antes de encenderlo** (pasos 1-2-4 de `director-motores`, nunca los hace Claude):
  1. Crear el proyecto de Google Cloud propio de este motor (YouTube Data API v3 + Analytics, pantalla de consentimiento «En producción», cliente OAuth de escritorio).
  2. Sacar la llave de cada canal (`escuela-sabatica-es`, `escola-sabatina-pt`) en OAuth Playground y pegarla como secreto (`GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `REFRESH_TOKEN_ES_SABATICA`, `REFRESH_TOKEN_PT_SABATINA`) en `motor-escuela-sabatica` (nunca en `canales-agent`, nunca en memoria de Claude).
  3. Instalar la app de GitHub de Claude en este repo.
  4. Recién ahí: apagar `escuela-sabatica-es` y `escola-sabatina-pt` en `canales-agent/canales.json` y encenderlos en el repo nuevo **en la misma hora** (nunca los dos motores subiendo el mismo canal). Hasta que esto pase, siguen activos y publicando desde `canales-agent`.
  5. Vigilar 7 días con `diagnostico.yml` antes del siguiente motor.

### Resto (12 motores)
Sin separar todavía; sin orden ni fecha decidida por el Fundador. Siguen activos en el motor base (`canales-agent`) con su prioridad normal.

## Decisiones pendientes del Fundador
- Orden y agrupación de los 12 motores restantes.
- Confirmar activación del Motor Escuela Sabática (pasos de arriba).
