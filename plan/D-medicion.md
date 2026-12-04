# Bloque D: Medición (de 51 a 60-70)

Empieza cuando el bloque C está cerrado. Es lo que convierte la estimación de puntos en una medición.

---

## D-50. Evals con y sin las skills

**Depende de:** C-60 a C-64.
**Archivos:** nuevo `evals/` (casos, rúbricas de evaluación, resultados), nuevo `evals/README.md`.

**Hacer:**
- Por cada skill, entre 3 y 5 casos realistas: la entrada (página, perfil, lista de leads, idea de post) y qué debería tener una buena salida. Entradas ficticias o públicas, nunca datos privados del usuario.
- Correr cada caso dos veces: con la skill instalada y sin ella (Claude solo, mismo pedido).
- Evaluar cada salida con comprobaciones objetivas primero (pasa el validador, respeta límites, no inventa pruebas, da la misma nota dos veces) y después con una rúbrica de calidad escrita en `evals/`.
- Guardar las salidas y las notas con fecha en `evals/results/<fecha>/`.
- Resumir en una tabla: skill, nota sin skill, nota con skill, diferencia.

**Aceptación:**
- Hay resultados guardados para las 13 skills.
- El resumen dice dónde la skill no mejora nada (eso también es un resultado útil).

**Nota:** si la sesión tiene la skill `skill-creator`, trae un flujo para correr evals de skills con y sin la skill; evaluar si conviene usarlo.

---

## D-51. Revisión a 30 días

**Depende de:** C-60, C-64, B-41.
**Archivos:** `claude-skills/linkedin-company-page-optimizer/SKILL.md` (sección nueva), nuevo `shared/scripts/compare.py`.

**Hacer:**
- Al terminar una auditoría, la skill guarda un snapshot: fecha, nota por criterio, métricas del lector de analíticas. Se guarda junto al perfil del usuario, no en el repo.
- `compare.py <snapshot_antes> <snapshot_después>`: diferencia por criterio y por métrica (frecuencia, interacción por post, seguidores).
- La skill, si encuentra un snapshot de hace 25 días o más, ofrece hacer la revisión y presenta la comparación.

**Aceptación:** con dos snapshots ficticios, `compare.py` da una tabla de antes, después y diferencia correcta.

---

## D-52. Comparación con competidores (opcional)

**Depende de:** C-60.
**Archivos:** `claude-skills/linkedin-company-page-optimizer/SKILL.md` (sección nueva).

**Hacer:** aplicar la rúbrica de página a 2 o 3 páginas rivales que dé el usuario y presentar una tabla con la nota por criterio de cada una. Solo con información pública que el usuario aporte. No inventar datos de los competidores.

**Aceptación:** la tabla sale de `score.py` y cada nota de un competidor tiene su evidencia.
