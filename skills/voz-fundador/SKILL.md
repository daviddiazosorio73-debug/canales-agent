---
name: voz-fundador
description: "Laboratorio de la voz clonada del Fundador para todos sus canales: le guía a grabar, limpia y mide sus audios (scripts/voz_lab.py), los clasifica por emoción, importancia, especialización y evento, propone las mejores referencias por emoción, las cifra y las deja listas para Chatterbox (tts.py elige la referencia según la emoción de cada escena). Úsala cuando el Fundador mande audios, diga «grabé», «mi voz», «voz clon», «suena raro», o pida mejorar cómo suena en un canal."
---

# Voz del Fundador · laboratorio de voz clonada

> Versión 1.0 · 2026-12-14 · Orden del Fundador: grabar, editar, compilar, analizar y mejorar su registro para usarlo como voz clon en todos los canales, con discriminación por emociones, importancia, especialización y eventos.

## Qué existe ya
- Voz clonada con Chatterbox (MIT, gratis) en `scripts/tts.py`; referencia cifrada `voces_ref/david.wav.enc` (se descifra con el secreto `VOICE_KEY` solo en el workflow).
- Estilos por escena (`emocion`): gancho, enfasis, narrativo, ensenanza, agil, calido, reflexivo, oracion; perfil `noticiero` para el Top 10.
- **Nuevo:** si existe `voces_ref/<emocion>.wav.enc` (o `<perfil>.wav.enc`), tts.py usa esa referencia para esa emoción; si no, `david.wav`.

## 1. Grabar (guía al Fundador, un paso a la vez)
- Celular a un palmo de la boca, cuarto pequeño con cortinas o ropa (absorbe eco), sin ventilador ni TV. Grabadora de voz del celular o nota de voz de WhatsApp.
- Por cada emoción, 2 o 3 tomas de **10 a 20 segundos**, habladas como en el canal (no leídas en monótono). Textos propios del Fundador, nunca de terceros.
- Nombre del archivo: `<emocion>_<especialidad>_<n>` → p. ej. `gancho_sermon_1`, `oracion_general_1`, `noticiero_top10_1`, `ensenanza_ciencia_1`.
- Especialidades: sermon (MayorDom), leccion (Escuela Sabática), ciencia (Cryptuline, Andreia, SPRI), noticiero (Top 10), tecnica (Pentágono, BRYCTO, IMEX), general.
- Eventos (opcional): navidad, semana-santa, aniversario, campana-especial. Importancia: alta (insignia), media, baja.

## 2. Procesar y analizar (sin Claude)
`python scripts/voz_lab.py <carpeta>`: limpia (mono 24 kHz, filtro de ruido suave, corte de silencios, -20 LUFS), mide duración, volumen, pico, ruido, SNR y % de voz activa, y da un veredicto por clip: **referencia** (10–20 s, SNR ≥ 25 dB, sin recorte), **útil** o **repetir** (con el motivo). Salida: `voz_lab/catalogo.json` (solo medidas y etiquetas). Los audios NO se suben al repo sin cifrar (la carpeta `voz_lab/` está en .gitignore).

## 3. Elegir, probar y aprobar
1. Por emoción, la mejor toma «referencia».
2. Prueba A/B con `probar-voz.yml`: la misma frase con la referencia actual y con la nueva.
3. **El Fundador aprueba** cuál suena más a él. Solo entonces: `openssl enc -aes-256-cbc -pbkdf2 -in <clip>.wav -out voces_ref/<emocion>.wav.enc -pass env:VOICE_KEY` (en el workflow o en su PC; nunca escribir la clave).
4. Anotar en `voz_lab` qué referencia rige por emoción y desde cuándo.

## 4. Mejorar con el tiempo
- Si un video suena raro (otra persona, metálico, acelerado): repetir la emoción de esa escena con más energía o menos ruido.
- Revisar cada mes: emociones sin referencia propia (`voz_lab.py` las lista al final).
- Ideas para ampliar (proponer al Fundador): intros grabadas de verdad para los insignia (más auténtico para la monetización), firma sonora corta por canal, una referencia por idioma si narra en portugués o inglés.

## Reglas
- La voz es del Fundador: nunca clonar otra persona; nunca compartir sus audios fuera del motor; siempre cifrados en el repo.
- Contenido sintético: los videos con voz clonada se declaran como tales en YouTube (ya lo hace el motor).
- Todo gratis.
