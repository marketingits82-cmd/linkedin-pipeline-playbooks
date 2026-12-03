# Bloque C: Integración por skill

Cada ticket es dueño de un grupo de skills. **Dos agentes nunca editan el mismo `SKILL.md`.** Los tickets C-60 a C-64 se lanzan en paralelo.

## Qué hace cada ticket en cada una de sus skills

Aplicar solo lo que corresponde a la skill (ver la tabla de abajo):

1. **Perfil:** al empezar, correr `scripts/profile.py missing --for <skill>`. Pedir al usuario solo lo que falta. Si no hay perfil, ofrecer crearlo con `profile.py init` o seguir preguntando como hoy.
2. **Rúbrica:** cambiar la puntuación en prosa por: Claude elige el nivel de cada criterio con su evidencia, guarda la evaluación en JSON y corre `scripts/score.py`. El texto de la skill ya no repite los criterios: los lee de `data/rubrics/<rúbrica>.json`.
3. **Validador:** antes de entregar cualquier texto listo para pegar, correr `scripts/validate.py` sobre cada campo. Corregir los errores. Mostrar los avisos al usuario en una sección corta "Checks".
4. **Lector:** cuando el usuario da un export, leerlo con `scripts/read_linkedin.py` en lugar de interpretarlo a mano.
5. Añadir la skill y sus archivos a `shared/manifest.json` y correr `tools/sync_shared.py`.
6. Mantener el cuerpo de `SKILL.md` por debajo de 500 líneas y cargar los archivos de `data/` solo cuando hacen falta.
7. Probar la skill con al menos tres pedidos realistas (regla de `CONTRIBUTING.md`) y anotar el resultado en el informe del ticket.

| Skill | Perfil | Rúbrica | Validador | Lector | Ticket |
|---|:-:|:-:|:-:|:-:|---|
| linkedin-company-page-optimizer | sí | company-page | sí | page-analytics (B-41) | C-60 |
| linkedin-featured-section-builder | sí | featured-asset | sí | | C-60 |
| linkedin-lead-scorer | sí | lead | | connections, leads | C-61 |
| linkedin-icp-finder | sí (escribe `icp`) | | | connections | C-61 |
| linkedin-about-section-writer | sí | | sí | | C-62 |
| linkedin-profile-optimizer | sí | personal-profile | sí | | C-62 |
| linkedin-positioning-coach | sí (escribe `company`) | | | | C-62 |
| linkedin-connection-request-writer | sí | | sí | | C-63 |
| linkedin-dm-writer | sí | | sí | | C-63 |
| linkedin-comment-to-dm-bridge | sí | | sí | | C-63 |
| linkedin-content-engine | sí | | sí | post-analytics (B-41) | C-64 |
| linkedin-content-repurposing-engine | sí | | sí | | C-64 |
| linkedin-case-study-builder | sí (escribe `proof`) | | sí | | C-64 |

Las skills que "escriben" una parte del perfil (icp-finder, positioning-coach, case-study-builder) ofrecen al final guardar su resultado en el perfil, con confirmación del usuario. Nunca lo sobrescriben sin preguntar.

---

## C-60. Página de empresa y Featured

**Depende de:** B-11, B-21, B-23, B-25, B-30. B-41 si ya está cerrado; si no, dejar el criterio Activity con su descriptor sin datos y abrir una nota para integrarlo después.
**Archivos:** `claude-skills/linkedin-company-page-optimizer/`, `claude-skills/linkedin-featured-section-builder/`, `shared/manifest.json`.

**Aceptación específica:**
- La auditoría de la página da la misma nota dos veces seguidas con la misma entrada.
- Tagline, descripción y especialidades se validan contra los límites antes de entregarse.
- El Featured da un total y una decisión Keep, Improve o Remove por activo, calculados por `score.py`.

## C-61. Lead scorer e ICP finder

**Depende de:** B-11, B-22, B-25, B-40.
**Archivos:** `claude-skills/linkedin-lead-scorer/`, `claude-skills/linkedin-icp-finder/`, `shared/manifest.json`.

**Aceptación específica:**
- Con un CSV de 50 leads ficticios, el scorer devuelve la tabla ordenada completa en una pasada, calculada por `score.py` en modo lote.
- El scorer lee el ICP del perfil y no lo vuelve a preguntar si está completo.
- El ICP finder ofrece guardar el ICP en el perfil.

## C-62. About, perfil personal y posicionamiento

**Depende de:** B-11, B-24, B-25, B-30.
**Archivos:** `claude-skills/linkedin-about-section-writer/`, `claude-skills/linkedin-profile-optimizer/`, `claude-skills/linkedin-positioning-coach/`, `shared/manifest.json`.

**Aceptación específica:**
- El About y el headline se validan contra sus límites y la lista de frases vacías.
- El perfil personal se puntúa con `personal-profile.json` en lugar de "weak / okay / strong".

## C-63. Conexión, DMs y paso de comentario a DM

**Depende de:** A-01, B-11, B-30.
**Archivos:** `claude-skills/linkedin-connection-request-writer/`, `claude-skills/linkedin-dm-writer/`, `claude-skills/linkedin-comment-to-dm-bridge/`, `shared/manifest.json`.

**Aceptación específica:**
- Ninguna nota de conexión entregada supera 200 caracteres salvo que el usuario haya confirmado 300.
- Los mensajes se validan por frases vacías y presión de venta.

## C-64. Contenido y casos de éxito

**Depende de:** B-11, B-30. B-41 si ya está cerrado.
**Archivos:** `claude-skills/linkedin-content-engine/`, `claude-skills/linkedin-content-repurposing-engine/`, `claude-skills/linkedin-case-study-builder/`, `shared/manifest.json`.

**Aceptación específica:**
- Los posts se validan contra el límite de 3.000 caracteres y la lista de frases vacías.
- El case study builder marca como aviso cualquier cifra que no esté en `proof` del perfil.
- Si hay analíticas, el content engine usa los mejores posts del usuario como referencia de formato y tema.

**Nota de orquestación:** C-60 a C-64 editan `shared/manifest.json` a la vez. Cada agente añade solo sus entradas; el orquestador resuelve los conflictos de ese archivo al juntar las ramas. Alternativa si se prefiere evitarlo: un archivo de manifiesto por skill (`shared/manifest.d/<skill>.json`), decisión que se toma en A-04.

---

## C-65. Documentación

**Depende de:** C-60 a C-64.
**Archivos:** `README.md`, `claude-skills/README.md`, `references/README.md`, `shared/README.md`.

**Hacer:**
- Explicar en `claude-skills/README.md`: cómo crear el perfil (`profile.py init`), dónde guardarlo, que no se sube al repo, y que las skills necesitan `python3`.
- Mencionar en el `README.md` principal qué añaden los scripts (validar, puntuar de forma repetible, leer exports).
- Documentar en `shared/README.md` cada script con un ejemplo de uso.

**Aceptación:** una persona nueva puede instalar una skill, crear su perfil y correr una auditoría siguiendo solo los README.
