# Sabores de México 1.1.0: pruebas en el juego

Estas pruebas aún no se han hecho en Minecraft Java 26.4.

## Preparación

1. Copia `dist/sabores_mexico_datapack.zip` en `saves/<mundo>/datapacks/` y `dist/sabores_mexico_resources.zip` en `resourcepacks/`. Luego activa el resource pack.
2. Dentro del mundo, ejecuta:

```
/reload
/datapack list
/recipe give @s sabores:guajolota
/recipe give @s sabores:torta_chilaquiles
/recipe give @s sabores:pambazo
/recipe give @s sabores:esquites
/recipe give @s sabores:quesillo
/recipe give @s sabores:compadre_mango
```

3. Usa supervivencia y obtén los ingredientes de prueba:

```
/gamemode survival
/give @s minecraft:bread 4
/give @s minecraft:wheat 8
/give @s minecraft:cooked_chicken
/give @s minecraft:sweet_berries 8
/give @s minecraft:beetroot
/give @s minecraft:milk_bucket 3
/give @s minecraft:potato
/give @s minecraft:cooked_porkchop
/give @s minecraft:bowl
/give @s minecraft:glass_bottle 2
/give @s minecraft:sugar_cane
/give @s minecraft:sugar
/give @s minecraft:apple
/effect clear @s
```

Para tener hambre y poder comer, usa `/effect give @s minecraft:hunger 30 50`.

## Pruebas por objeto

| Objeto | Receta (sin forma) | Qué comprobar |
| --- | --- | --- |
| Guajolota | pan, trigo, pollo cocido, bayas dulces | 14/14. Al comerla, Lentitud I por 10 s. Requiere tener hambre. |
| Torta de chilaquiles | pan, trigo, betabel, bayas, cubeta de leche | Al elaborarla, la cubeta vacía queda en la mesa. Resistencia al fuego por 45 s (pruébalo con `/setblock ~ ~ ~2 lava`). |
| Pambazo | pan, papa, chuleta cocida, bayas | Absorción I por 30 s (corazones amarillos). |
| Esquites | tazón, 2 trigos, bayas | Al comerlos, devuelve el tazón. Visión nocturna por 30 s. |
| Quesillo | 2 cubetas de leche | Devuelve 2 cubetas vacías al elaborarse. Se come más rápido que una galleta (0.8 s). |
| Compadre de mango | botella, caña, azúcar, manzana | Animación y sonido de beber. Se apila hasta 16 y devuelve la botella. Fuerza I por 30 s y náusea por 10 s. |

## Comprobaciones generales

- [ ] `/reload` no muestra errores (revisa también `latest.log`).
- [ ] Las 6 texturas y nombres aparecen en el inventario, en la mano y en el suelo, en es_mx y en en_us.
- [ ] Los 6 platillos de la versión 1.0.0 siguen funcionando igual.
- [ ] Logros: `/advancement revoke @s everything` y después come los platillos. «Banquete Mexicano» debe pedir los 12.
- [ ] Riesgos conocidos: un bolillo sirve como pan en las tortas y el compadre puede convertirse en azúcar. Decide si los aceptas.
