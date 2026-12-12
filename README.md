# Sabores de México

Data pack y resource pack de comidas mexicanas para **Minecraft Java 26.4** (sin mods).

- **Data pack:** formato `129.0` (recetas, hambre, saturación, efectos y logros).
- **Resource pack:** formato `104.0` (texturas 16×16, modelos e idiomas `es_mx`/`en_us`).

## Estructura del proyecto

- `catalogo/comidas.json`: única fuente de verdad del contenido.
- `arte/`: texturas PNG originales (16×16).
- `scripts/validar.py`: valida el catálogo (campos, ids, ingredientes/efectos vanilla y choques de recetas).
- `scripts/construir.py`: genera ambos archivos ZIP en `dist/`.
- `.agents/skills/agregar-comida/SKILL.md`: habilidad para agregar platillos nuevos sin modificar el generador.
- `docs/PLAN.md` y `docs/RELEASE_1.0.0.md`: plan de trabajo y notas de versión.
- `dist/`: archivos ZIP generados automáticamente (no editar manualmente).

## Uso rápido

```bash
python3 scripts/validar.py
python3 scripts/construir.py
```

## Instalación en Minecraft

1. Copia `dist/sabores_mexico_datapack.zip` en la carpeta `datapacks/` de tu mundo.
2. Copia `dist/sabores_mexico_resources.zip` en la carpeta `resourcepacks/` de Minecraft y actívalo en el menú de paquetes de recursos.
3. Ejecuta `/reload` dentro del mundo.
