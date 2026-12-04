# Plan de mejora: de 30 a 51 (y después a 60-70)

Plan de trabajo en tickets para que agentes lo ejecuten por bloques. Cada ticket dice qué hacer, qué archivos toca, de qué depende y cómo se comprueba que está terminado.

## Objetivo

Que el paquete de skills haga cosas que Claude no haría igual sin él:

| Mejora | Puntos estimados | Tickets |
|---|---:|---|
| Validador compartido (límites, frases vacías, marcas sin resolver) | +7 | A-02, A-03, B-30, B-31, C-* |
| Rúbricas en datos con script de puntuación | +6 | B-20 a B-25, C-* |
| Lector de datos de LinkedIn (CSV de conexiones o leads, analíticas) | +5 | B-40, B-41, C-* |
| Perfil compartido (ICP, voz, pruebas verificadas) | +3 | B-10, B-11, C-* |
| **Total estimado** | **+21 (de 30 a 51)** | |
| Evals, revisión a 30 días, comparación con competidores | hasta 60-70 | D-50 a D-52 |

Los puntos son una estimación, no una medición. Los evals del bloque D son la medición real.

## Cómo ejecutar este plan en una sesión nueva

Este plan está pensado para que lo ejecute una sesión de Claude Code que no conoce la conversación en la que se escribió. Todo lo necesario está en `plan/`.

### Requisitos

- La sesión tiene que partir de una rama que contenga la carpeta `plan/`. Mientras el plan no esté en `main`, está en la rama `claude/gracious-brahmagupta-837tv4`. Si la sesión arranca en otra rama sin `plan/`, primero: `git fetch origin claude/gracious-brahmagupta-837tv4 && git merge --no-edit FETCH_HEAD`.
- `python3` 3.9 o superior.
- Acceso web a `www.linkedin.com/help` (ticket A-03).

### Prompt de arranque

Pegar esto en la sesión nueva:

```text
Eres el orquestador del plan que está en plan/README.md de este repo.
Lee plan/README.md y los cuatro archivos de bloque antes de hacer nada.
Ejecuta la siguiente oleada pendiente según la tabla "Estado de los tickets",
siguiendo la sección "Procedimiento del orquestador".
Al cerrar la oleada, actualiza la tabla de estado, haz commit y push,
dame un informe corto y espera mi confirmación antes de la siguiente oleada.
No ejecutes tickets bloqueados ni tomes decisiones que el plan marca como del usuario.
```

### Procedimiento del orquestador

1. **Rama de trabajo:** la rama de desarrollo asignada a la sesión. Todo se junta y se sube ahí. No abrir pull requests salvo que el usuario lo pida.
2. **Elegir la oleada:** la primera de la tabla "Orden de ejecución" que tenga tickets en estado `pendiente` y todas sus dependencias en `hecho`.
3. **Lanzar un subagente por ticket o grupo de tickets** de la oleada, en paralelo, con aislamiento en worktree, usando la plantilla de abajo. Si la sesión no puede lanzar subagentes, ejecutar los tickets uno a uno en la propia sesión.
4. **Revisar** el informe de cada subagente contra los criterios de aceptación del ticket. Si falta alguno, devolverle el ticket con lo que falta, una vez. Si sigue fallando, marcarlo `bloqueado` con el motivo.
5. **Juntar** las ramas de los subagentes en la rama de trabajo, en el orden de la tabla. Resolver conflictos solo en archivos compartidos previstos (por ejemplo `references/README.md`); si hay un conflicto en otro archivo, parar y avisar al usuario.
6. **Comprobar** en la rama de trabajo, cuando existan: `python3 -m unittest discover -s shared/tests` y `python3 tools/sync_shared.py --check` y `python3 tools/check_repo.py`. Si algo falla, corregirlo o devolver el ticket antes de cerrar la oleada.
7. **Cerrar la oleada:** actualizar "Estado de los tickets" (estado y una línea de nota), commit `plan: oleada N cerrada`, push.
8. **Decisiones del usuario:** si un ticket necesita una decisión que no está resuelta en este archivo (por ejemplo P-2), no inventarla: preguntar al usuario y seguir con lo demás.

### Plantilla para cada subagente

```text
Trabajas en el repo linkedin-pipeline-playbooks. Tu tarea es el ticket <ID> de plan/<archivo de bloque>.
Lee primero, en este orden: plan/README.md (sección "Convenciones para todos los agentes"),
CONTRIBUTING.md y el ticket <ID> completo.
Haz solo lo que pide el ticket y toca solo los archivos que lista. No edites nada en plan/.
Haz un commit con el mensaje "<ID>: <resumen corto en inglés>".
Termina con un informe: archivos cambiados, pruebas que corriste y su resultado,
cada criterio de aceptación con "cumplido" o "no cumplido" y por qué.
```

## Estado de los tickets

Solo el orquestador edita esta tabla. Estados: `pendiente`, `en curso`, `hecho`, `bloqueado`.

| Ticket | Estado | Nota |
|---|---|---|
| A-01 | hecho | Nota de conexión en dm-writer: 200 por defecto, 300 solo si el usuario lo confirma |
| A-02 | hecho | 5 marcas canónicas; `[CONFIRM]` fusionada en `[PROOF NEEDED]`; `[ICP]` pasa a hueco `[the ICP]`; enlaces `[NOTICE]` pasan a `[NOTICE file]` |
| A-03 | hecho | 16 campos en JSON. LinkedIn Help no publica límites de página de empresa ni de Featured: van como `to_verify` (tagline y descripción con fuente LinkedIn Learning; especialidades, una especialidad y Featured sin valor fiable, `max: null`) |
| A-04 | hecho | `shared/`, `tools/sync_shared.py` con manifiestos en `shared/manifest.d/`; las carpetas `scripts/` y `data/` de cada skill las gestiona la herramienta |
| A-05 | hecho | Referencias a PromiseClick eliminadas; atribución en `NOTICE` |
| A-06 | hecho | `.github/workflows/checks.yml` y `tools/check_repo.py`; la coherencia Markdown y JSON de límites y marcas (A-02, A-03) se comprueba aquí |
| B-10 | hecho | Esquema y ejemplo ficticio (Lumen Ledger). Añadido `shared/scripts/schema_lite.py`: validador mínimo de JSON Schema que reutilizan B-11 y B-25 |
| B-11 | hecho | `profile.py` con `locate`, `check`, `get`, `missing --for` e `init` (nunca sobrescribe). `profile-requirements.json` cubre las 13 skills. Los valores vacíos cuentan como faltantes, así que el perfil de `init` pasa `check` |
| B-20 | hecho | `score.py` con tiers por porcentaje, descalificadores, `gates` (para la regla del Featured, B-23) y `--weights` (pesos propios del lead scorer, B-22). Necesita `schema_lite.py` en el manifiesto. En la oleada 5, el modo lote pasa a ordenar por tier y luego por total |
| B-21 | hecho | 7 áreas, total sobre 14, tiers Strong, Needs work y Weak. Activity con umbrales de analíticas y alternativa por el feed visible cuando no hay datos |
| B-22 | hecho | Pesos fijos; pesos propios con `--weights`, registrados en la salida. 4 descalificadores duros y un `gate` (rol fuera del grupo de compra, como mucho C). 6 fixtures: A, B, C, nota baja, competidor y pesos propios |
| B-23 | hecho | Total sobre 10 y tiers Keep, Improve y Remove. La interacción no es criterio; dos `gates` de relevancia ICP. Enlace roto y oferta caducada son descalificadores |
| B-24 | hecho | 7 secciones con niveles 0 a 2, total sobre 14, tiers Weak, Okay y Strong |
| B-25 | hecho | `shared/tests/test_rubrics.py`: esquema, ejemplos y descriptores únicos, nota esperada de cada fixture, y resultado idéntico al puntuar dos veces, con claves en otro orden, por la línea de comandos y por lotes |
| B-30 | hecho | `validate.py`: límites (cuenta en puntos de código y UTF-16, usa el mayor), frases vacías en los dos idiomas, marcas y huecos sin rellenar, y pruebas sin verificar contra el perfil. El corte de See more no se comprueba porque la referencia no tiene valor; se activa si se añade `see_more_cut` |
| B-31 | hecho | 39 entradas en inglés y 37 en español; patrones acotados con `exceptions` y frases `not_flagged` comprobadas por pruebas |
| B-40 | hecho | `read_linkedin.py connections` y `leads --map`; mapas de ejemplo en `shared/data/lead-maps/` (clay, sales-navigator, generic-crm) |
| B-41 | bloqueado | Espera P-2 (export real de analíticas) |
| C-60 | hecho | Perfil, `score.py` (company-page, featured-asset) y `validate.py` en las dos skills. Featured se puntúa en un lote y el tier es la decisión Keep, Improve o Remove. Activity usa el descriptor sin datos hasta B-41 (pendiente integrar el lector) |
| C-61 | hecho | El scorer lee el ICP del perfil, los CSV con `read_linkedin.py` y puntúa todo en un lote; probado con 50 leads ficticios. El ICP finder lee el export de conexiones y ofrece guardar `icp` con confirmación |
| C-62 | hecho | About y headline validados; el perfil personal se puntúa con `personal-profile.json`. El posicionamiento ofrece guardar `company` con confirmación |
| C-63 | hecho | Notas validadas contra 200 caracteres salvo confirmación de 300; DMs, InMail y respuestas públicas validados (frases vacías, presión de venta, huecos) |
| C-64 | hecho | Posts validados contra 3.000 caracteres; el case study builder avisa de cifras y clientes fuera de `proof` y ofrece guardar pruebas nuevas. Mejores posts por tasa de interacción si el usuario da analíticas; lector pendiente de B-41 |
| C-65 | hecho | Requisitos (`python3` 3.9+), instalación con `scripts/` y `data/`, perfil (`init`, `check`, orden de búsqueda, privacidad), primera auditoría y cada script con un ejemplo ejecutable. Recorrido de persona nueva hecho en un `HOME` vacío |
| D-50 | hecho | `evals/`: 39 casos ficticios (3 por skill, uno en español), cada uno con y sin skills en sesiones `claude -p` aisladas; juez ciego (Opus) más validador, cifras sin respaldo y repetibilidad. Dos tandas del 2026-12-04: Opus 86,2 sin skills y 95,8 con ellas; Sonnet 83,5 y 96,2. Sin mejora clara: content engine con los dos modelos; DM writer y about writer con Opus. 19 ejecuciones repetidas tras corregir que el juez no veía los archivos guardados. Coste total: unos 40 USD |
| D-51 | pendiente | Necesita B-41 |
| D-52 | pendiente | Opcional |

### Propuestas tras D-50 (pendientes de decisión del usuario)

Salen de los resultados de `evals/` y no son tickets todavía:

- Afinar los descriptores de nivel de `featured-asset.json`: en las dos repeticiones, uno o dos elementos cambiaron entre Improve y Keep.
- `linkedin-dm-writer`: cuando se pide una plantilla para envíos masivos, avisar del riesgo y proponer segmentar, en lugar de añadir una cadencia automática (caso `dm-02`).
- `linkedin-about-section-writer`: marcar como suposición cualquier detalle biográfico que no esté en el perfil (caso `about-02`).
- `linkedin-content-repurposing-engine`: en notas de una llamada con un cliente se activó el case study builder (caso `rep-03`); revisar las descripciones si se quiere separar mejor.

## Bloques

| Bloque | Archivo | Qué produce | Edita `SKILL.md` |
|---|---|---|---|
| A. Base | [A-base.md](A-base.md) | Correcciones, referencias completas, arquitectura, CI | Solo A-01 y A-02 |
| B. Herramientas compartidas | [B-herramientas.md](B-herramientas.md) | Perfil, motor de rúbricas, rúbricas, validador, lectores | No |
| C. Integración por skill | [C-integracion.md](C-integracion.md) | Cada skill usa las herramientas | Sí, cada ticket tiene sus skills |
| D. Medición | [D-medicion.md](D-medicion.md) | Evals, revisión a 30 días, competidores | No (salvo D-51) |

La regla que evita conflictos entre agentes: **el bloque B no toca ningún `SKILL.md`**. Toda la edición de skills se concentra en el bloque C, repartida para que dos agentes nunca editen el mismo archivo a la vez.

## Orden de ejecución (oleadas)

Los tickets de una misma oleada se pueden lanzar en paralelo. Una oleada empieza cuando la anterior está cerrada.

| Oleada | Tickets en paralelo | Notas |
|---|---|---|
| 0 | A-05, solo | **Hecho** |
| 1 | A-01 + A-02 (un agente), A-03, A-04 + A-06 (un agente) | **Hecho** |
| 2 | B-10, B-20, B-31, B-40 | **Hecho** |
| 3 | B-11, B-21, B-22, B-23, B-24, B-30 | **Hecho** |
| 4 | B-25 | **Hecho** |
| 5 | C-60, C-61, C-62, C-63, C-64 | **Hecho** |
| 6 | C-65 | **Hecho** |
| 7 | D-50, D-51, D-52 | D-50 **hecho**. D-51 espera B-41; D-52 es opcional y necesita páginas de competidores |
| Bloqueado | B-41 | Necesita un export real de analíticas (ver decisiones) |

Dependencias principales:

- A-01 -> A-02 -> B-30
- A-03 -> B-30
- A-04 -> todo el bloque B
- B-10 -> B-11 -> C-60 a C-64
- B-20 -> B-21 a B-24 -> B-25 -> C-60, C-61, C-62
- B-10 y B-31 -> B-30 -> C-60, C-62, C-63, C-64
- B-40 -> B-41 (bloqueado por P-2) y C-61
- C-60 a C-64 -> C-65 -> bloque D

## Decisiones del usuario

| Id | Pregunta | Bloquea |
|---|---|---|
| P-1 | ¿Qué hacer con las referencias a PromiseClick? **Resuelto:** eliminarlas todas. | A-05 |
| P-2 | Un export real de analíticas de la página y de posts, descargado desde LinkedIn (anonimizado si hace falta). Solo para ver las columnas reales; no se sube al repo. Sin él, el lector de analíticas se escribiría a ciegas. | B-41 |
| P-3 | Idiomas de la lista de frases vacías. **Resuelto:** inglés y español. | B-31 |
| P-4 | ¿Se quita también la atribución de la licencia CC BY 4.0? **Resuelto:** no. Se conserva en un archivo `NOTICE` en la raíz; todo lo demás se elimina. | A-05 |

## Convenciones para todos los agentes

- **Rama:** cada subagente trabaja en su worktree; el orquestador junta todo en la rama de trabajo de la sesión. Un commit por ticket, con el id en el mensaje (`B-30: validator core`).
- **Idioma:** el contenido público del repo (skills, referencias, scripts, documentación) sigue en inglés, como el resto del repo. Este plan está en español.
- **Reglas de `CONTRIBUTING.md`:** sin guiones largos ni medios (em dash, en dash), enlaces locales que resuelvan, nada de `TODO`, fuentes oficiales para límites de la plataforma, fecha de última verificación en referencias.
- **Código:** Python 3.9 o superior, solo biblioteca estándar. Pruebas con `unittest`. Sin dependencias externas salvo que el ticket lo diga.
- **Datos personales:** nunca subir datos reales del usuario. Los ejemplos usan empresas y personas ficticias, marcadas como tales.
- **Estado:** los agentes no editan los archivos de `plan/`. El orquestador lleva el estado de cada ticket.
- **Cierre de ticket:** el agente informa qué cambió, qué pruebas corrió y su resultado, y cualquier criterio de aceptación que no pudo cumplir.
