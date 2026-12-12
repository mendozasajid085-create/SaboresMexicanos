# Sabores de México — Notas de versión 1.0.0

**Fecha:** 12 de diciembre de 2026  
**Compatibilidad objetivo:** Minecraft Java Edition **26.4** (sin mods)  
**Formatos:** Data pack `129` · Resource pack `104`

## Archivos incluidos

- `dist/sabores_mexico_datapack.zip`: recetas sin forma (`data/sabores/recipe/`), componentes de comida/efectos y 3 logros (`data/sabores/advancement/`).
- `dist/sabores_mexico_resources.zip`: texturas provisionales 16×16 (`assets/sabores/textures/item/`), modelos (`models/item/`), definiciones de ítems (`items/`) y traducciones (`es_mx` y `en_us`).

## Platillos incluidos (6)

| Platillo | ID | Ingredientes (sin forma) | Hambre / Saturación | Efecto |
| --- | --- | --- | --- | --- |
| Chilaquiles | `chilaquiles` | Tazón, trigo, betabel, bayas dulces, cubeta de leche | 10 / 12 | Resistencia al fuego (60 s) |
| Bolillo | `bolillo` | 3 trigos, azúcar | 6 / 7 | Ninguno |
| Tacos al pastor | `tacos_al_pastor` | Chuleta cocida, trigo, bayas dulces | 9 / 11 | Velocidad (45 s) |
| Pozole | `pozole` | Tazón, chuleta cocida, trigo, zanahoria | 12 / 14 | Regeneración (8 s) |
| Pan de muerto | `pan_de_muerto` | 3 trigos, azúcar, huevo | 6 / 7 | Visión nocturna (60 s) |
| Mole | `mole` | Tazón, pollo cocido, granos de cacao, bayas dulces, azúcar | 11 / 13 | Absorción (60 s) |

## Logros incluidos (3)

1. **Sabores de México (`sabores:root`):** prueba tu primer platillo mexicano.
2. **¡Qué Picoso! (`sabores:que_picoso`):** come unos chilaquiles.
3. **Banquete Mexicano (`sabores:banquete_mexicano`):** prueba los 6 platillos del catálogo (+100 XP).

## Instalación

1. Copia `dist/sabores_mexico_datapack.zip` en la carpeta `datapacks/` de tu mundo.
2. Copia `dist/sabores_mexico_resources.zip` en la carpeta `resourcepacks/` de Minecraft y actívalo en Opciones → Paquetes de recursos.
3. Ejecuta `/reload` dentro del mundo.

## Lista de pruebas pendientes en Minecraft Java 26.4

- [ ] `/reload` no muestra errores en el chat ni en el registro del juego.
- [ ] `/datapack list` muestra `sabores_mexico_datapack.zip` como activo.
- [ ] Cada una de las 6 recetas funciona en la mesa de trabajo en modo supervivencia.
- [ ] Al comer chilaquiles, pozole y mole se recupera el tazón.
- [ ] Los efectos (resistencia al fuego, velocidad, regeneración, visión nocturna, absorción) se aplican con su duración correcta.
- [ ] Las recetas vanilla (como el pan normal) siguen funcionando sin conflicto.
- [ ] Los nombres (`es_mx` / `en_us`) y las 6 texturas 16×16 se muestran correctamente en inventario, mano y suelo.
- [ ] Los 3 logros aparecen y se desbloquean correctamente al comer los platillos.
