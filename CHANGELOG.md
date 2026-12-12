# Changelog

Todos los cambios notables de **Sabores de México** se documentan en este archivo.

## [1.0.0] - 2026-12-12

### Agregado
- **T1. Base:** estructura inicial de carpetas (`catalogo/`, `arte/`, `scripts/`, `docs/`, `dist/`), `AGENTS.md`, `README.md`, `CHANGELOG.md`, `docs/PLAN.md`, `.gitignore` e inicialización de Git.
- **T2. Catálogo:** creación de `catalogo/comidas.json` con los chilaquiles y `scripts/validar.py` para validar campos obligatorios, ids únicos, ingredientes/efectos vanilla y colisiones de recetas.
- **T3. Generador:** creación de `scripts/construir.py` para generar `dist/sabores_mexico_datapack.zip` (formato 129) y `dist/sabores_mexico_resources.zip` (formato 104) con recetas, idiomas (`es_mx`, `en_us`) y soporte automático de texturas/modelos (`assets/sabores/items/`, `models/item/`, `textures/item/`).
- **T4. Menú:** agregados bolillo, tacos al pastor, pozole y pan de muerto en `catalogo/comidas.json`.
- **T5. Arte:** creadas las texturas provisionales de 16×16 en `arte/` para los 5 platillos iniciales (`bolillo.png`, `chilaquiles.png`, `tacos_al_pastor.png`, `pozole.png`, `pan_de_muerto.png`).
- **T6. Logros:** generación automática de los tres logros (`sabores:root`, `sabores:que_picoso`, `sabores:banquete_mexicano`) en `scripts/construir.py` mediante `minecraft:custom_data` y `minecraft:consume_item`, con traducciones `es_mx` y `en_us`.
- **T7. Habilidad:** creación de `.agents/skills/agregar-comida/SKILL.md` y adición de **Mole** (`mole`, efecto absorción 60 s, textura `arte/mole.png`) de principio a fin sin modificar el generador.
- **T8. Publicación:** empaquetado de la versión `1.0.0` con notas de versión (`docs/RELEASE_1.0.0.md`) y ambos ZIP generados en `dist/`.
