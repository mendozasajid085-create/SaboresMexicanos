# Sabores de México

Data pack y resource pack de comidas mexicanas para **Minecraft Java 26.4** (sin mods).

- **Data pack:** formato `129.0` (recetas, hambre, saturación, efectos y logros).
- **Resource pack:** formato `104.0` (texturas y modelos de ítems).

## Estructura del proyecto

- `catalogo/`: catálogo único de comidas (`comidas.json`).
- `arte/`: texturas PNG originales (16×16).
- `scripts/`: herramientas de validación (`validar.py`) y construcción (`construir.py`).
- `docs/PLAN.md`: plan de trabajo y diseño del proyecto.
- `dist/`: archivos ZIP generados automáticamente (no editar manualmente).

## Instalación en Minecraft

1. Genera los packs ejecutando `python3 scripts/construir.py` (disponible a partir de T3).
2. Copia `dist/sabores_mexico_datapack.zip` en la carpeta `datapacks/` de tu mundo.
3. Copia `dist/sabores_mexico_resources.zip` en la carpeta `resourcepacks/` de Minecraft y actívalo en el menú de paquetes de recursos.
4. Ejecuta `/reload` dentro del mundo.
