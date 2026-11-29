---
name: "ahorro-contexto"
description: "Regula el contexto de cada conversación y tarea del Fundador: tope de 100k tokens con compactación propia (punto de control en el Proyecto) y estrategias para gastar menos tokens sin perder contexto. Úsala SIEMPRE en toda conversación, tarea programada o sesión de código del Fundador, y cuando diga «compacta», «punto de control», «continuar», «retoma» o «ahorra tokens»."
---

# Ahorro de contexto

> Versión 1.0 · 2026-11-29 · Tope de 100k con compactación propia, punto de control en el Proyecto y reglas de ahorro.

## Lo que esta skill puede y no puede hacer

- No cambia el umbral de compactación de la plataforma. Ese umbral lo fija la app, no una skill. Lo que sí hace es que Claude **se compacte solo** al llegar a unos 100k: guarda el estado en un punto de control y sigue trabajando con un resumen corto.
- Claude no ve un contador exacto de tokens. El tope se calcula de forma aproximada (ver «Cómo estimar»). Si la plataforma avisa del uso de contexto, ese aviso manda.

## 1. Tope de 100k: compactación propia

**Cómo estimar** (aproximado; 1 token ≈ 4 caracteres; en español, unas 0,75 palabras por token):
- Cada lectura de archivo o salida de comando larga (>200 líneas) suma unos 3-8k.
- Cada respuesta larga de Claude suma 1-2k.
- Llevar la cuenta por bloques. Al pasar de unos **80k** → preparar el punto de control. Al llegar a unos **100k** → compactar.

**Al compactar:**
1. Escribe `claude/checkpoint-<tema>.md` en el Proyecto (`project_write`; reemplaza el anterior del mismo tema, no crees uno nuevo por cada compactación). Máx. 400 palabras:
   - **Objetivo** (1 línea).
   - **Hecho** (rutas, commits, IDs, cifras exactas; nada de narración).
   - **Decisiones del Fundador** con fecha.
   - **Pendiente** en orden, con el siguiente paso concreto.
   - **Archivos clave** (ruta + qué línea o sección importa).
   - **No repetir** (lo que ya se probó y falló).
2. Desde ahí, trabaja SOLO con ese resumen. No vuelvas a citar ni releer lo de antes salvo que haga falta.
3. Dile al Fundador en 1 línea: «Contexto compactado en checkpoint-<tema>. Para seguir con menos gasto, abre un chat nuevo y escribe: continuar <tema>».
4. Si la conversación pasa otra vez de unos 100k sobre el resumen, repite (el checkpoint se actualiza).

**Al retomar** («continuar <tema>», «retoma»): lee solo `claude/checkpoint-<tema>.md` y lo que su «Pendiente» pida. No releas el historial ni el repo completo.

## 2. Estrategias de ahorro (siempre activas)

**Leer menos**
- Grep o Glob antes que Read. Lee con `offset`/`limit` solo la sección que hace falta.
- No releas un archivo que ya está en el contexto ni uno que acabas de editar.
- Salidas de comandos recortadas: `| head`, `| tail`, `-q`, `--format`, `wc -l`. Nunca vuelques JSON enteros; extrae campos con python o jq.
- Proyecto: `project_search` antes que `project_read` de documentos largos.

**Delegar lo pesado**
- Barridos de muchos archivos o búsquedas web largas → un subagente (Explore o general-purpose) que devuelva solo la conclusión. Su lectura no entra en este contexto.
- No delegues lo que se resuelve con 1-3 llamadas.

**Escribir menos**
- Respuestas cortas: resultado + siguiente paso. Sin repetir lo que el Fundador ya vio ni recapitular cada paso.
- Ediciones con Edit (solo el trozo que cambia), no reescribir archivos enteros.
- Llamadas independientes en paralelo, en un solo bloque.

**Memoria fuera de la conversación**
- Lo que debe durar (decisiones, estado de canales, rutas) va al Proyecto o a `CLAUDE.md` del repo, no a la conversación. Así un chat nuevo arranca barato.
- Un tema por chat. Tema nuevo → chat nuevo con su checkpoint.

**Tareas programadas**
- El prompt dice exactamente qué leer. Si no hay trabajo → terminar en silencio a la primera comprobación.
- Una sola comprobación barata al inicio (p. ej. `grep -l` + `ls`) antes de leer archivos grandes.
- Plazo y corte duro: no empezar trabajo nuevo cerca del límite.

## 3. Lo que nunca se sacrifica por ahorrar

- Verificar antes de afirmar (datos, citas, cifras). Si ahorrar obliga a suponer, no se ahorra.
- Las reglas de cada canal (director-canales y su skill) siguen mandando.
- Un checkpoint jamás omite una decisión del Fundador ni un pendiente.
