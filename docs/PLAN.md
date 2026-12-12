# Plan de trabajo: Data Pack «Sabores de México» (Java 26.4)

Plan de trabajo · 12 de diciembre de 2026

## Objetivo y alcance

Agregar comidas mexicanas a Minecraft Java 26.4 sin mods. El proyecto tiene dos partes:

- **Data pack:** recetas, hambre, saturación, efectos y logros. Usa el formato **129.0**.
- **Resource pack:** texturas y modelos propios. Usa el formato **104.0**.

Un data pack no puede registrar ítems nuevos. Cada platillo será un ítem de vanilla con nombre, propiedades y apariencia modificados mediante componentes.

La primera versión incluye el bolillo, los chilaquiles y tres platillos más. Lo demás queda para después.

El desarrollo lo hace un agente de programación como Antigravity. Una persona aprueba los cambios y prueba dentro del juego. El contenido nuevo se agrega desde un catálogo, sin reescribir el proyecto.

## Menú propuesto

Los valores son un punto de partida y se ajustan en las pruebas. El hambre se mide en puntos (2 puntos = 1 muslo).

| Platillo | Ítem base | Ingredientes | Hambre / saturación | Efecto |
| --- | --- | --- | --- | --- |
| Bolillo | bread | 3 trigos + 1 azúcar | 6 / 7 | Ninguno |
| Chilaquiles | mushroom_stew | tazón, trigo (totopos), betabel (jitomate), bayas dulces (chile), cubeta de leche (crema) | 10 / 12 | Resistencia al fuego, 60 s |
| Tacos al pastor | cooked_porkchop | chuleta cocida, trigo, bayas dulces | 9 / 11 | Velocidad, 45 s |
| Pozole | rabbit_stew | tazón, chuleta cocida, trigo, zanahoria | 12 / 14 | Regeneración, 8 s |
| Pan de muerto | bread | 3 trigos, azúcar, huevo | 6 / 7 | Visión nocturna, 60 s |

**Segunda tanda:** mole (absorción), elote, agua de horchata y chocolate caliente.

## Tareas para el agente

El agente hace una tarea a la vez y se detiene para que la persona la revise.

| Tarea | Trabajo del agente | Se acepta cuando | Revisión humana |
| --- | --- | --- | --- |
| T1. Base | Crear carpetas, AGENTS.md, README y CHANGELOG; iniciar Git | La estructura coincide con este plan | Leer AGENTS.md |
| T2. Catálogo | Crear `comidas.json` con los chilaquiles y escribir `validar.py` | El validador rechaza campos faltantes, ids repetidos e ingredientes mal escritos | Revisar los valores |
| T3. Generador | Escribir `construir.py` para crear recetas, modelos, idiomas y ZIP | Un solo comando genera ambos packs | Probar los chilaquiles en el juego |
| T4. Menú | Agregar bolillo, tacos, pozole y pan de muerto | El validador pasa sin errores | Cocinar y comer cada platillo |
| T5. Arte | Crear texturas provisionales de 16×16 | Ningún platillo muestra textura faltante | Aprobar o redibujar |
| T6. Logros | Generar los tres logros | Los logros cargan sin errores | Desbloquearlos |
| T7. Habilidad | Crear `agregar-comida` | Agrega mole de principio a fin sin cambiar el generador | Probar el mole |
| T8. Publicación | Empaquetar la versión 1.0.0 | Hay dos ZIP y notas de versión | Publicar |

## Estructura de archivos

```
sabores_mexico/
  AGENTS.md              reglas del proyecto
  CHANGELOG.md           historial de versiones
  .agents/skills/agregar-comida/SKILL.md
  catalogo/comidas.json  única fuente del contenido
  arte/                  texturas PNG originales
  scripts/               validar.py y construir.py
  docs/PLAN.md           copia de este plan
  dist/                  generado, no se edita
    sabores_mexico_datapack.zip
    sabores_mexico_resources.zip
```

El data pack va en la carpeta `datapacks` del mundo. El resource pack va en la carpeta `resourcepacks` del juego.

## Archivos para el prototipo

`pack.mcmeta` del data pack:

```json
{
  "pack": {
    "description": "Sabores de México",
    "min_format": 129,
    "max_format": 129
  }
}
```

`data/sabores/recipe/chilaquiles.json`:

```json
{
  "type": "minecraft:crafting_shapeless",
  "ingredients": [
    "minecraft:bowl",
    "minecraft:wheat",
    "minecraft:beetroot",
    "minecraft:sweet_berries",
    "minecraft:milk_bucket"
  ],
  "result": {
    "id": "minecraft:mushroom_stew",
    "count": 1,
    "components": {
      "minecraft:item_name": "Chilaquiles",
      "minecraft:food": {
        "nutrition": 10,
        "saturation": 12,
        "can_always_eat": true
      },
      "minecraft:consumable": {
        "on_consume_effects": [
          {
            "type": "minecraft:apply_effects",
            "effects": [
              { "id": "minecraft:fire_resistance", "duration": 1200 }
            ]
          }
        ]
      }
    }
  }
}
```

La duración se mide en ticks: 1200 equivalen a 60 segundos. Cuando exista la textura, agrega a los componentes `"minecraft:item_model": "sabores:chilaquiles"`.

## Pruebas

- [ ] `/reload` no muestra errores en el chat ni en el registro del juego.
- [ ] `/datapack list` muestra el pack como activo.
- [ ] Cada receta funciona en la mesa de trabajo en modo supervivencia.
- [ ] Los chilaquiles permiten resistir lava o fuego durante 60 segundos.
- [ ] Al comer chilaquiles y pozole se recupera el tazón.
- [ ] Las recetas de vanilla, como el pan normal, siguen funcionando.
- [ ] Los nombres y texturas se ven bien en inventario, mano y suelo.

## Riesgos y decisiones

- **Ingredientes personalizados:** las recetas normales reconocen el tipo de ítem, no su nombre ni sus componentes. Una «tortilla» hecha a partir de otro ítem podría sustituirse por el original. Por eso la versión 1.0 usa ingredientes de vanilla.
- **Bolillo o pan:** este plan conserva el pan y agrega el bolillo. Para reemplazarlo, se puede sobrescribir `data/minecraft/recipe/bread.json`.
- **Versiones nuevas:** si se juega en una revisión posterior a 26.4, hay que confirmar el número de formato.
- **Balance:** la resistencia al fuego es muy útil en el Nether. El costo de la leche ayuda, y la duración puede bajar si resulta demasiado fuerte.

## Ideas para después

- Piñata que suelte dulces al romperla.
- Ofrenda de Día de Muertos con flores de cempasúchil.
- Sombrero y sarape como piezas de vestimenta.
- Disco con música de mariachi original o con licencia libre.
- Aldeano taquero con intercambios propios.

## Configuración del agente

Antigravity lee las reglas de `AGENTS.md` y las habilidades de `.agents/skills/`.

Contenido de `AGENTS.md`:

```markdown
# Sabores de México

Data pack y resource pack para Minecraft Java 26.4.
Formatos: datos 129.0, recursos 104.0. Plan completo: docs/PLAN.md.

## Reglas
- El contenido se edita en catalogo/comidas.json. Nunca edites dist/.
- No inventes componentes ni rutas: confirma en minecraft.wiki que existan en 26.4.
- Antes de terminar, ejecuta validar.py y construir.py.
- No cambies ids ya publicados: los ítems guardados perderían su referencia.
- Haz una tarea a la vez, anota el cambio en CHANGELOG.md y espera revisión.
- No digas que algo funciona en el juego si nadie lo ha probado.
- Pide permiso antes de instalar programas, descargar el servidor o publicar.
```

Contenido de `.agents/skills/agregar-comida/SKILL.md`:

```markdown
---
name: agregar-comida
description: Agrega o modifica una comida del pack. Úsala cuando pidan un platillo o bebida nueva.
---

1. Pide los datos que falten: nombre, ingredientes, hambre, saturación y efectos.
2. Comprueba que el id no exista y que la receta no choque con otra.
3. Agrega la entrada en catalogo/comidas.json y su textura en arte/.
4. Ejecuta scripts/validar.py y scripts/construir.py.
5. Anota el cambio en CHANGELOG.md y sube la versión.
6. Entrega una lista de pruebas para hacer en el juego.
```

## Cómo actualizar y agregar cosas

Cada comida es una entrada del catálogo. El generador crea los demás archivos a partir de ella.

```json
{
  "version_catalogo": 1,
  "comidas": [
    {
      "id": "chilaquiles",
      "nombre": { "es_mx": "Chilaquiles", "en_us": "Chilaquiles" },
      "item_base": "minecraft:mushroom_stew",
      "ingredientes": ["minecraft:bowl", "minecraft:wheat", "minecraft:beetroot", "minecraft:sweet_berries", "minecraft:milk_bucket"],
      "hambre": 10,
      "saturacion": 12,
      "siempre_comestible": true,
      "efectos": [{ "id": "minecraft:fire_resistance", "segundos": 60, "nivel": 1 }],
      "textura": "chilaquiles.png"
    }
  ]
}
```

Para agregar algo, basta pedirle al agente: «Usa agregar-comida para crear elote con queso y chile».

- **Versiones:** 1.0.1 corrige errores, 1.1.0 agrega contenido y 2.0.0 rompe la compatibilidad.
- **Contenido de otro tipo:** bloques decorativos, piñatas o aldeanos requieren primero un catálogo y un generador propios.
- **Nueva versión de Minecraft:** crear una rama, cambiar los formatos, revisar la lista de cambios y repetir las pruebas.

## Instrucción inicial

Exporta este documento como Markdown y guárdalo como `docs/PLAN.md` en una carpeta vacía. Ábrela en Antigravity y envía:

```
Lee docs/PLAN.md. Haz solamente la tarea T1: crea la estructura y los archivos
de reglas. Antes de escribir, muéstrame tu plan. Al terminar, resume qué creaste,
qué debo revisar y espera mi aprobación para continuar con T2.
```

## Fuentes

- [Java Edition 26.4, Minecraft Wiki](https://minecraft.wiki/w/Java_Edition_26.4)
- [Pack format, Minecraft Wiki](https://minecraft.wiki/w/Pack_format)
- [Building Managed Agents, Google AI for Developers](https://ai.google.dev/gemini-api/docs/custom-agents.md.txt)
- [The complete guide to Google Antigravity, Flavio Copes](https://flaviocopes.com/antigravity/)
