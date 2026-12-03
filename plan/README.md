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
| 0 | A-05, solo | Toca casi todo el repo. Espera la respuesta a P-4 |
| 1 | A-01 + A-02 (un agente), A-03, A-04 + A-06 (un agente) | |
| 2 | B-10, B-20, B-31, B-40 | |
| 3 | B-11, B-21, B-22, B-23, B-24, B-30 | B-21 a B-24 solo crean JSON y fixtures |
| 4 | B-25 | Pruebas de repetibilidad de todas las rúbricas |
| 5 | C-60, C-61, C-62, C-63, C-64 | Cada agente es dueño de sus skills |
| 6 | C-65 | Documentación de instalación y README |
| 7 | D-50, D-51, D-52 | D-52 es opcional |
| Bloqueado | B-41 | Necesita un export real de analíticas (ver decisiones) |

Dependencias principales:

- A-01 -> A-02 -> B-30
- A-03 -> B-30
- A-04 -> todo el bloque B
- B-10 -> B-11 -> C-60 a C-64
- B-20 -> B-21 a B-24 -> B-25 -> C-60, C-61, C-62
- B-31 -> B-30 -> C-60, C-62, C-63, C-64
- B-40 -> B-41 (bloqueado por P-2) y C-61
- C-60 a C-64 -> C-65 -> bloque D

## Decisiones del usuario

| Id | Pregunta | Bloquea |
|---|---|---|
| P-1 | ¿Qué hacer con las referencias a PromiseClick? **Resuelto:** eliminarlas todas. | A-05 |
| P-2 | Un export real de analíticas de la página y de posts, descargado desde LinkedIn (anonimizado si hace falta). Solo para ver las columnas reales; no se sube al repo. Sin él, el lector de analíticas se escribiría a ciegas. | B-41 |
| P-3 | Idiomas de la lista de frases vacías. **Resuelto:** inglés y español. | B-31 |
| P-4 | El contenido actual se publicó con licencia CC BY 4.0, que obliga a atribuir al autor original si se reutiliza. Si el usuario es el titular de PromiseClick (o tiene su permiso), se elimina todo. Si no, hay que dejar un aviso mínimo de atribución (por ejemplo un archivo `NOTICE` con el autor original, la licencia y "modificado"), aunque se quiten todos los demás enlaces y menciones. | A-05 |

## Convenciones para todos los agentes

- **Rama:** trabajar en la rama que indique el orquestador. Un commit por ticket, con el id en el mensaje (`B-30: validator core`).
- **Idioma:** el contenido público del repo (skills, referencias, scripts, documentación) sigue en inglés, como el resto del repo. Este plan está en español.
- **Reglas de `CONTRIBUTING.md`:** sin guiones largos ni medios (em dash, en dash), enlaces locales que resuelvan, nada de `TODO`, fuentes oficiales para límites de la plataforma, fecha de última verificación en referencias.
- **Código:** Python 3.9 o superior, solo biblioteca estándar. Pruebas con `unittest`. Sin dependencias externas salvo que el ticket lo diga.
- **Datos personales:** nunca subir datos reales del usuario. Los ejemplos usan empresas y personas ficticias, marcadas como tales.
- **Estado:** los agentes no editan los archivos de `plan/`. El orquestador lleva el estado de cada ticket.
- **Cierre de ticket:** el agente informa qué cambió, qué pruebas corrió y su resultado, y cualquier criterio de aceptación que no pudo cumplir.
