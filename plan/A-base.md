# Bloque A: Base

Correcciones y decisiones que el resto del plan necesita. Son tickets pequeños.

---

## A-01. Corregir la nota de conexión en dm-writer

**Depende de:** nada.
**Archivos:** `claude-skills/linkedin-dm-writer/SKILL.md`

**Problema:** `linkedin-dm-writer` dice que la nota de conexión puede tener "~300 characters". `linkedin-connection-request-writer` y `references/linkedin-character-limits.md` dicen 200 en cuentas Basic y hasta 300 solo en superficies Premium documentadas.

**Hacer:**
- Cambiar la línea del framework "Connection note" para que use 200 por defecto y 300 solo si el usuario confirma que su interfaz lo muestra.
- Enlazar a `linkedin-connection-request-writer` para notas de conexión, igual que hace la tabla "Choose the right skill".

**Aceptación:**
- Ninguna skill del repo dice un límite de nota de conexión distinto de 200 / 300 Premium (`grep -rn "300 characters" claude-skills` solo devuelve usos coherentes).

---

## A-02. Unificar las marcas de información pendiente

**Depende de:** A-01 (mismo agente, para no editar dm-writer dos veces en paralelo).
**Archivos:** nuevo `references/placeholder-markers.md`, nuevo `references/placeholder-markers.json`, `references/README.md`, y los `SKILL.md` que usan marcas.

**Problema:** las skills usan siete marcas distintas: `[PROOF NEEDED]`, `[DETAIL NEEDED]`, `[PERMISSION NEEDED]`, `[REVIEW NEEDED]`, `[CONFIRM]`, `[ANONYMIZED]`, `[ICP]`. El validador (B-30) necesita una lista cerrada.

**Hacer:**
- Crear `references/placeholder-markers.md` con la lista canónica. Para cada marca: qué significa, si bloquea la entrega (por ejemplo `[PROOF NEEDED]` bloquea, `[ANONYMIZED]` no) y un ejemplo.
- Decidir si alguna marca se fusiona con otra (por ejemplo `[CONFIRM]` dentro de `[REVIEW NEEDED]`). Justificarlo en el archivo.
- Actualizar los `SKILL.md` para que usen solo marcas de la lista.
- Crear `references/placeholder-markers.json` con la misma lista, para el validador (B-30): `{"markers": [{"marker": "[PROOF NEEDED]", "blocking": true, "meaning": "..."}]}`.
- Añadir el archivo a `references/README.md`.

**Aceptación:**
- `grep -rhoE "\[[A-Z][A-Z ]+\]" claude-skills | sort -u` devuelve solo marcas que están en la lista canónica.
- La lista indica para cada marca si bloquea o no.
- El JSON y el Markdown tienen exactamente las mismas marcas.

---

## A-03. Completar los límites de caracteres y crear la versión en datos

**Depende de:** nada. Necesita acceso web para verificar fuentes.
**Archivos:** `references/linkedin-character-limits.md`, nuevo `references/linkedin-character-limits.json`, `references/README.md`.

**Problema:** la referencia no tiene los campos que usan varias skills: tagline de la página de empresa, About o descripción de la página, especialidades, CTA, y los textos del Featured (título y descripción). Además solo existe en Markdown, y un script no puede leerla de forma fiable.

**Hacer:**
- Verificar en LinkedIn Help (u otra fuente oficial) los límites de: tagline de página (se cree 120), descripción de página (se cree 2.000), especialidades (número máximo y largo de cada una), y los campos del Featured. Si un límite no tiene fuente oficial, ponerlo en la tabla "Working limit to verify", no en "Confirmed".
- Añadir esos campos al Markdown con fuente y actualizar "Last verified".
- Crear `linkedin-character-limits.json` con todos los campos del Markdown. Formato propuesto:

```json
{
  "last_verified": "YYYY-MM-DD",
  "fields": {
    "company_page_tagline": {
      "max": 120,
      "status": "confirmed",
      "source": "https://www.linkedin.com/help/...",
      "note": "..."
    }
  }
}
```

- `status` es `confirmed` o `to_verify`. Los ids de campo están en inglés y en `snake_case`.
- Añadir una prueba (o un paso del CI de A-06) que compruebe que todos los campos del Markdown están en el JSON y que los números coinciden.

**Aceptación:**
- El JSON tiene, como mínimo: post, artículo, nota de conexión Basic y Premium, asunto y cuerpo de InMail, headline y About del perfil, comentario, tagline y descripción de página, especialidades, y los campos del Featured.
- Cada campo tiene `source` o `status: to_verify`.
- La prueba de coherencia Markdown y JSON pasa.

---

## A-04. Decidir la arquitectura del código compartido

**Depende de:** nada. **Debe cerrarse antes del bloque B.**
**Archivos:** nuevo `shared/README.md`, nuevo `tools/sync_shared.py`, `CONTRIBUTING.md`, `.gitignore`.

**Problema:** las skills se instalan copiando una sola carpeta a `~/.claude/skills/<skill>/`. Un script que viva fuera de esa carpeta no viaja con la skill. El código compartido necesita una fuente única y una forma de llegar a cada skill.

**Propuesta (el agente la implementa salvo que encuentre un problema serio, y en ese caso lo informa):**
- Fuente única en `shared/`:
  - `shared/scripts/` para los scripts (`validate.py`, `score.py`, `profile.py`, `read_linkedin.py`).
  - `shared/data/` para los datos que leen los scripts (límites, marcas, frases vacías, rúbricas).
- `tools/sync_shared.py` copia a cada skill solo lo que esa skill usa, según un manifiesto por skill en `shared/manifest.d/<skill>.json` (lista de archivos). Un archivo por skill evita que los agentes del bloque C choquen editando el mismo manifiesto. Destino: `claude-skills/<skill>/scripts/` y `claude-skills/<skill>/data/`.
- Fuentes que se pueden copiar: `shared/scripts/`, `shared/data/` y los JSON de `references/` (`linkedin-character-limits.json`, `placeholder-markers.json`). Los JSON de `references/` siguen viviendo ahí porque acompañan a su versión en Markdown.
- `tools/sync_shared.py --check` falla si alguna copia difiere de la fuente. Lo usa el CI.
- Las copias se suben al repo, para que copiar la carpeta de una skill siga siendo suficiente para instalarla.
- El perfil del usuario (B-10) nunca vive en el repo. Añadir `linkedin-profile.json` a `.gitignore`.
- Actualizar `CONTRIBUTING.md`: nuevas carpetas `shared/`, `tools/`, `plan/`, y la regla "edita en `shared/`, nunca en la copia de la skill; luego corre `tools/sync_shared.py`".

**Aceptación:**
- `python3 tools/sync_shared.py` y `python3 tools/sync_shared.py --check` funcionan sin manifiestos y con un manifiesto de ejemplo (que se borra al terminar).
- `CONTRIBUTING.md` explica el flujo en cinco líneas o menos.

---

## A-05. Eliminar todas las referencias a PromiseClick

**Decisión del usuario (P-1):** eliminar toda referencia a PromiseClick del repo.
**Estado:** hecho. P-4 resuelto: la atribución se conserva en `NOTICE`.
**Archivos:** los 13 `SKILL.md`, `README.md`, `CONTRIBUTING.md`, los README de cada carpeta, `references/linkedin-character-limits.md`, `templates/`, `prompts/founder-hooks.md`, `frameworks/clay-to-linkedin-prospecting-workflow.md`.

**Alcance medido (unas 45 apariciones en 22 archivos):**
- Pies de página "Part of ... by PromiseClick" y "Maintained by PromiseClick" en casi todos los archivos.
- Enlaces a `github.com/promiseclick0-eng/linkedin-pipeline-playbooks`.
- Enlaces a `promiseclick.com`: biblioteca de playbooks, blog, páginas de herramientas, y herramientas gratuitas que forman parte de un flujo (post formatter, About formatter, headline generator, post preview).
- La regla de `CONTRIBUTING.md` sobre enlaces a páginas de PromiseClick.

**Hacer:**
- Quitar pies de página y menciones de marca. Si un pie solo decía la licencia, dejar solo "Licensed CC BY 4.0." o quitarlo.
- Enlaces del repo `promiseclick0-eng`: cambiarlos por rutas relativas dentro del repo.
- Enlaces a herramientas de `promiseclick.com` usadas en un flujo (por ejemplo, el paso 6 a 8 de "Formatting workflow" en la referencia de límites): quitar el enlace y reescribir el paso para que no dependa de una herramienta externa (por ejemplo, "Preview in LinkedIn before publishing" o "Run `validate.py`" cuando exista B-30). No sustituirlos por herramientas de otra marca sin preguntar.
- Enlaces a artículos de blog o guías: quitarlos. Si el texto pierde una fuente necesaria para una afirmación, sustituirla por una fuente oficial (LinkedIn Help, documentación de Clay) o quitar la afirmación.
- Atribución según la respuesta a P-4.

**Aceptación:**
- `grep -rni "promiseclick" --exclude-dir=.git --exclude-dir=plan .` no devuelve nada (salvo `NOTICE`, que conserva la atribución).
- Ningún flujo de una skill o referencia quedó con un paso roto o un enlace muerto.

**Nota de orquestación:** toca los 13 `SKILL.md` y casi todo el repo. Hacerlo solo, antes o después de la oleada 1, nunca en paralelo con A-02 ni con el bloque C. Recomendado: hacerlo primero, solo.

---

## A-06. Integración continua

**Depende de:** A-04 (mismo agente).
**Archivos:** nuevo `.github/workflows/checks.yml`, nuevo `tools/check_repo.py` si hace falta.

**Hacer:** un workflow que corra en cada push y pull request:
- `python3 -m unittest discover` sobre `shared/` y `tools/`.
- `python3 tools/sync_shared.py --check`.
- Comprobaciones de `CONTRIBUTING.md` que se pueden automatizar: enlaces locales que resuelven, sin `TODO` (excluyendo `plan/`, que menciona la regla), sin guiones largos ni medios, frontmatter con `name` y `description` en cada `SKILL.md`, cuerpo de `SKILL.md` por debajo de 500 líneas.

**Aceptación:**
- El workflow pasa en la rama actual.
- Si se introduce a propósito un enlace roto o un guion largo, el workflow falla (comprobarlo en local con `tools/check_repo.py`).
