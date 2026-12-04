# Bloque B: Herramientas compartidas

Todo vive en `shared/` (ver A-04). **Ningún ticket de este bloque edita un `SKILL.md`.** La integración en las skills es el bloque C.

Cada script:
- Se ejecuta con `python3 shared/scripts/<script>.py`.
- Da salida legible por defecto y JSON con `--json`, para que la skill pueda leerla.
- Devuelve código 0 si todo está bien, 1 si hay problemas que bloquean la entrega, 2 si la entrada es inválida.
- Tiene pruebas `unittest` en `shared/tests/`.

---

## Perfil compartido (+3)

### B-10. Esquema y ejemplo del perfil

**Depende de:** A-04.
**Archivos:** nuevo `shared/data/profile.schema.json`, nuevo `shared/data/profile.example.json`.

**Problema:** 10 de las 13 skills piden el ICP, 7 piden la voz y 9 piden pruebas. El usuario responde lo mismo en cada skill.

**Hacer:**
- Definir el esquema con, como mínimo:
  - `company`: nombre, web, oferta, mecanismo, resultado principal.
  - `icp`: roles, tipo y tamaño de empresa, sector, etapa, región, disparadores (triggers), descalificadores.
  - `voice`: tono, palabras que sí usa, palabras que no usa, dos o tres ejemplos de texto real del usuario.
  - `proof`: lista de pruebas. Cada una con `claim`, `type` (cliente, cifra, testimonio, certificación), `source` (dónde se puede verificar), `permission` (`public`, `anonymized`, `private`) y `verified_on`.
  - `cta`: acción principal que el usuario quiere del visitante.
- El ejemplo usa una empresa ficticia, claramente marcada como ficticia.
- Orden de búsqueda del archivo del usuario, documentado en el esquema: variable `LINKEDIN_PROFILE`, luego `./linkedin-profile.json`, luego `~/.claude/linkedin-profile.json`.

**Aceptación:**
- El ejemplo cumple el esquema.
- Ningún dato del ejemplo parece real.

### B-11. Script del perfil

**Depende de:** B-10.
**Archivos:** nuevo `shared/scripts/profile.py`, `shared/tests/test_profile.py`.

**Hacer:**
- `profile.py locate`: dice qué archivo de perfil encontró, o que no hay.
- `profile.py check`: valida el archivo contra el esquema (sin dependencias: validador mínimo propio para el subconjunto de JSON Schema que se use) y lista los campos que faltan.
- `profile.py get <ruta>`: devuelve una parte (`icp`, `proof`, `voice.examples`) para que la skill solo cargue lo que necesita.
- `profile.py missing --for <skill>`: lista los campos que esa skill necesita y faltan, según `shared/data/profile-requirements.json` (skill: campos requeridos).
- `profile.py init`: crea un perfil vacío a partir del ejemplo, sin datos ficticios, en la ruta elegida.

**Aceptación:**
- Pruebas para: perfil válido, perfil con campos faltantes, perfil con JSON roto, sin perfil.
- `profile.py init` nunca sobrescribe un archivo existente.

---

## Rúbricas en datos (+6)

### B-20. Formato de rúbrica y motor de puntuación

**Depende de:** A-04.
**Archivos:** nuevo `shared/data/rubric.schema.json`, nuevo `shared/scripts/score.py`, `shared/tests/test_score.py`.

**Hacer:**
- Formato de rúbrica: lista de criterios. Cada criterio tiene `id`, `name`, `weight` o `max_points`, y `levels`. Cada nivel tiene `points`, `descriptor` (qué tiene que pasar para merecer esa nota, en términos observables) y `example`.
- Campos opcionales a nivel de rúbrica: `tiers` (rangos con nombre, por ejemplo A, B, C), `hard_disqualifiers` (condiciones que fuerzan el nivel más bajo) y `fix_priority` (cómo ordenar las mejoras).
- `score.py --rubric <archivo> --input <evaluación.json>`. La evaluación tiene, por criterio, el nivel elegido y la evidencia que lo justifica. El script:
  - Rechaza una evaluación sin evidencia en algún criterio.
  - Calcula el total y el tier.
  - Devuelve las tres mejoras con más impacto: los criterios con más puntos posibles por ganar, desempatados por `fix_priority`.
- Modo por lotes: `--input` acepta una lista (para puntuar muchos leads de una vez) y devuelve una tabla ordenada.
- Clave del diseño: **Claude elige el nivel con la evidencia; el script hace la aritmética y el orden.** Así la misma evaluación siempre da la misma nota.

**Aceptación:**
- Pruebas con una rúbrica de juguete: total, tiers, descalificador, top 3, lote y rechazo por falta de evidencia.

### B-21. Rúbrica de la página de empresa

**Depende de:** B-20.
**Archivos:** nuevo `shared/data/rubrics/company-page.json`, fixtures en `shared/tests/fixtures/company-page/`.

**Hacer:** pasar las siete áreas de `linkedin-company-page-optimizer` (Completeness, Positioning, Discoverability, Trust, Conversion, Consistency, Activity) a la rúbrica, con descriptores 0, 1 y 2 observables y un ejemplo por nivel. Para Activity, definir los niveles con datos que pueda dar el lector de analíticas (B-41: posts por semana, interacción por post) y un descriptor alternativo para cuando no hay datos.

**Aceptación:** tres fixtures (página débil, media y fuerte) con su nota esperada.

### B-22. Rúbrica del lead scorer

**Depende de:** B-20.
**Archivos:** nuevo `shared/data/rubrics/lead.json`, fixtures en `shared/tests/fixtures/lead/`.

**Hacer:**
- Pasar el modelo de `linkedin-lead-scorer` (Role fit 30, Company fit 25, Decision power 15, Intent 20, Reachability 10, tiers A, B, C, descalificado) con niveles concretos por criterio. Por ejemplo, Role fit: 30 comprador directo, 15 influenciador, 0 irrelevante.
- Hoy la skill dice "adjust weights to the user's ICP". Eso rompe la repetibilidad. Reemplazarlo por pesos fijos y, si el usuario pide otros, un archivo de pesos propio que queda registrado en la salida.
- Descalificadores duros como `hard_disqualifiers`.

**Aceptación:** cinco fixtures (uno por tier y uno descalificado) con su nota esperada.

### B-23. Rúbrica del Featured

**Depende de:** B-20.
**Archivos:** nuevo `shared/data/rubrics/featured-asset.json`, fixtures en `shared/tests/fixtures/featured/`.

**Hacer:** pasar los cinco criterios de `linkedin-featured-section-builder` (ICP relevance, Clarity before the click, Evidence strength, Freshness, Next-step value) con niveles 0, 1 y 2. Añadir el total, que hoy no existe, y una regla que traduzca la nota a Keep, Improve o Remove. Respetar la regla de la skill: la interacción alta no compensa poca relevancia.

**Aceptación:** tres fixtures, uno para cada resultado (Keep, Improve, Remove).

### B-24. Rúbrica del perfil personal

**Depende de:** B-20.
**Archivos:** nuevo `shared/data/rubrics/personal-profile.json`, fixtures en `shared/tests/fixtures/personal-profile/`.

**Hacer:** reemplazar el "weak / okay / strong" de `linkedin-profile-optimizer` por criterios con niveles 0, 1 y 2 para cada sección que la skill audita.

**Aceptación:** tres fixtures (perfil débil, medio y fuerte) con su nota esperada.

### B-25. Prueba de repetibilidad

**Depende de:** B-21, B-22, B-23, B-24.
**Archivos:** `shared/tests/test_rubrics.py`.

**Hacer:**
- Validar que cada rúbrica cumple `rubric.schema.json`.
- Puntuar cada fixture y comparar con la nota esperada.
- Puntuar cada fixture dos veces y comprobar que el resultado es idéntico, incluido el orden del top 3.
- Comprobar que todo descriptor tiene ejemplo y que no hay dos niveles con el mismo descriptor.

**Aceptación:** todas las pruebas pasan en el CI.

---

## Validador compartido (+7)

### B-31. Lista de frases vacías

**Depende de:** A-04. Idiomas: inglés y español (P-3 resuelto).
**Archivos:** nuevo `shared/data/banned-phrases.json`.

**Hacer:**
- Lista por idioma con: la frase o patrón, la categoría (superlativo sin prueba, relleno, jerga, presión de venta), la gravedad (`error` o `warning`) y una sugerencia breve de qué poner en su lugar.
- Partir de lo que ya dicen las skills (leading, innovative, world-class, full-service) y añadir equivalentes en español (líder, innovador, de clase mundial, integral, soluciones 360).
- Evitar falsos positivos obvios: por ejemplo "leader" en un título real ("Team Leader") no es una frase vacía. Documentar cómo se maneja (lista de excepciones o contexto).

**Aceptación:** al menos 30 entradas por idioma, cada una con sugerencia.

### B-30. Script validador

**Depende de:** A-02, A-03, A-04, B-10, B-31. También B-10: la comprobación contra el perfil lee el JSON del perfil según `profile.schema.json`, sin depender de B-11, que se hace en paralelo.
**Archivos:** nuevo `shared/scripts/validate.py`, `shared/tests/test_validate.py`, fixtures en `shared/tests/fixtures/validate/`.

**Hacer:**
- Entrada: `validate.py --field <id_de_campo> --file <texto>` o un JSON con varios campos (`{"company_page_tagline": "...", "company_page_description": "..."}`). Los ids de campo son los de `linkedin-character-limits.json`.
- Comprobaciones:
  1. **Límites:** cuenta caracteres como LinkedIn (espacios y saltos de línea incluidos; documentar cómo cuentan los emoji). Error si supera el máximo. Aviso si el campo es `to_verify`.
  2. **Corte visible:** para About y posts, aviso si la idea principal no está antes del corte de "See more" (usar el valor de la referencia si existe; si no, no comprobarlo).
  3. **Frases vacías:** según `banned-phrases.json`, con la sugerencia.
  4. **Marcas pendientes:** según `references/placeholder-markers.json` (A-02). Error para las que bloquean.
  5. **Pruebas no verificadas (si hay perfil):** cifras, porcentajes y nombres de clientes que aparecen en el texto pero no en `proof` del perfil. Aviso, no error.
- Salida: lista de problemas con campo, tipo, gravedad, posición y sugerencia.

**Aceptación:**
- Pruebas para cada tipo de comprobación, con casos que pasan y que fallan.
- Prueba en español y en inglés.
- Un texto limpio da código 0 y ningún problema.

---

## Lector de datos de LinkedIn (+5)

### B-40. Lector de CSV de conexiones y de leads

**Depende de:** A-04.
**Archivos:** nuevo `shared/scripts/read_linkedin.py`, `shared/tests/test_read_linkedin.py`, fixtures ficticios en `shared/tests/fixtures/exports/`.

**Hacer:**
- `read_linkedin.py connections <Connections.csv>`: lee el export de conexiones de LinkedIn (el archivo trae líneas de nota antes de la cabecera; detectarla en lugar de suponer en qué línea está). Normaliza a: nombre, apellido, URL, email si existe, empresa, cargo, fecha de conexión.
- `read_linkedin.py leads <archivo.csv> --map <mapa.json>`: lee un CSV de leads de cualquier origen (Sales Navigator, Clay, CRM) con un mapa de columnas. Incluir mapas de ejemplo.
- Salida en JSON lista para B-22 y `score.py` en modo lote.
- Fixtures 100 % ficticios.

**Aceptación:**
- Pruebas con: cabecera en otra línea, columnas en otro orden, comas dentro de campos, UTF-8 con BOM, filas vacías.

### B-41. Lector de analíticas (posts y página)

**Depende de:** B-40 y la respuesta del usuario a **P-2. Bloqueado hasta tener un export real.**
**Archivos:** `shared/scripts/read_linkedin.py` (nuevos subcomandos), fixtures en `shared/tests/fixtures/exports/`.

**Hacer:**
- Estudiar el export real (los de LinkedIn suelen ser `.xls` o `.xlsx` con varias hojas, y sus columnas cambian). Decidir con el usuario si:
  - se exige guardar como CSV antes (sin dependencias), o
  - se admite `.xlsx` con `openpyxl` como dependencia opcional (con un mensaje claro si no está instalada).
- `read_linkedin.py page-analytics <archivo>` y `read_linkedin.py post-analytics <archivo>`. Calcular:
  - Frecuencia de publicación: posts por semana en el periodo, y semanas sin publicar.
  - Interacción por post: reacciones, comentarios, compartidos, tasa de interacción si el export trae impresiones.
  - Mejores y peores cinco posts por tasa de interacción, no por volumen.
  - Para página: evolución de seguidores y visitantes si vienen en el export.
- Salida en JSON con los campos que usa el criterio Activity de B-21.
- Los fixtures se derivan del export real pero con todo el contenido reemplazado por texto ficticio.

**Aceptación:**
- Funciona con el export real que dio el usuario (sin subirlo al repo).
- Un cambio de nombre de columna da un error claro, no un número equivocado.
