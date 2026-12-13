#!/usr/bin/env python3
"""Valida catalogo/comidas.json para Sabores de México (Minecraft Java 26.4)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT_DIR / "catalogo" / "comidas.json"

ID_RE = re.compile(r"^[a-z0-9_]+$")
NAMESPACED_ID_RE = re.compile(r"^minecraft:[a-z0-9_]+$")
TEXTURA_RE = re.compile(r"^[a-z0-9_]+\.png$")

CAMPOS_OBLIGATORIOS = (
    "id",
    "nombre",
    "item_base",
    "ingredientes",
    "hambre",
    "saturacion",
    "siempre_comestible",
    "efectos",
    "textura",
)

# Ítems vanilla de Minecraft Java 26.4 admitidos como item_base o ingredientes.
ITEMS_VANILLA_VALIDOS = {
    "minecraft:apple",
    "minecraft:baked_potato",
    "minecraft:beef",
    "minecraft:beetroot",
    "minecraft:beetroot_seeds",
    "minecraft:beetroot_soup",
    "minecraft:blaze_powder",
    "minecraft:blue_egg",
    "minecraft:bowl",
    "minecraft:bread",
    "minecraft:brown_egg",
    "minecraft:brown_mushroom",
    "minecraft:cake",
    "minecraft:carrot",
    "minecraft:chicken",
    "minecraft:chorus_fruit",
    "minecraft:cocoa_beans",
    "minecraft:cod",
    "minecraft:cooked_beef",
    "minecraft:cooked_chicken",
    "minecraft:cooked_cod",
    "minecraft:cooked_mutton",
    "minecraft:cooked_porkchop",
    "minecraft:cooked_rabbit",
    "minecraft:cooked_salmon",
    "minecraft:cookie",
    "minecraft:dried_kelp",
    "minecraft:egg",
    "minecraft:enchanted_golden_apple",
    "minecraft:fermented_spider_eye",
    "minecraft:glass_bottle",
    "minecraft:glistering_melon_slice",
    "minecraft:glow_berries",
    "minecraft:gold_nugget",
    "minecraft:golden_apple",
    "minecraft:golden_carrot",
    "minecraft:honey_bottle",
    "minecraft:honeycomb",
    "minecraft:ice",
    "minecraft:kelp",
    "minecraft:melon_seeds",
    "minecraft:melon_slice",
    "minecraft:milk_bucket",
    "minecraft:mushroom_stew",
    "minecraft:mutton",
    "minecraft:paper",
    "minecraft:poisonous_potato",
    "minecraft:porkchop",
    "minecraft:potato",
    "minecraft:potion",
    "minecraft:pufferfish",
    "minecraft:pumpkin",
    "minecraft:pumpkin_pie",
    "minecraft:pumpkin_seeds",
    "minecraft:rabbit",
    "minecraft:rabbit_stew",
    "minecraft:red_mushroom",
    "minecraft:rotten_flesh",
    "minecraft:salmon",
    "minecraft:snowball",
    "minecraft:spider_eye",
    "minecraft:stick",
    "minecraft:sugar",
    "minecraft:sugar_cane",
    "minecraft:suspicious_stew",
    "minecraft:sweet_berries",
    "minecraft:tropical_fish",
    "minecraft:water_bucket",
    "minecraft:wheat",
    "minecraft:wheat_seeds",
}

EFECTOS_VANILLA_VALIDOS = {
    "minecraft:absorption",
    "minecraft:blindness",
    "minecraft:conduit_power",
    "minecraft:darkness",
    "minecraft:dolphins_grace",
    "minecraft:fire_resistance",
    "minecraft:glowing",
    "minecraft:haste",
    "minecraft:health_boost",
    "minecraft:hero_of_the_village",
    "minecraft:hunger",
    "minecraft:instant_damage",
    "minecraft:instant_health",
    "minecraft:invisibility",
    "minecraft:jump_boost",
    "minecraft:levitation",
    "minecraft:luck",
    "minecraft:mining_fatigue",
    "minecraft:nausea",
    "minecraft:night_vision",
    "minecraft:poison",
    "minecraft:regeneration",
    "minecraft:resistance",
    "minecraft:saturation",
    "minecraft:slow_falling",
    "minecraft:slowness",
    "minecraft:speed",
    "minecraft:strength",
    "minecraft:water_breathing",
    "minecraft:weakness",
    "minecraft:wither",
}


def es_entero(valor: object) -> bool:
    return isinstance(valor, int) and not isinstance(valor, bool)


def es_numero(valor: object) -> bool:
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def validar_item_vanilla(valor: object, contexto: str, errores: list[str]) -> None:
    if not isinstance(valor, str) or not NAMESPACED_ID_RE.match(valor):
        errores.append(
            f"{contexto}: '{valor}' debe tener formato 'minecraft:<id>' en minúsculas."
        )
        return
    if valor not in ITEMS_VANILLA_VALIDOS:
        errores.append(
            f"{contexto}: ítem vanilla desconocido o mal escrito: '{valor}'."
        )


# Animaciones válidas de minecraft:consumable según minecraft.wiki (26.4).
ANIMACIONES_VALIDAS = {
    "none", "eat", "drink", "block", "bow", "spear", "crossbow",
    "spyglass", "toot_horn", "brush", "bundle", "trident",
}
SONIDO_RE = re.compile(r"^minecraft:[a-z0-9_.]+$")

# Recetas vanilla sin forma que usan ingredientes de comida (conjunto exacto).
# Si una comida usa exactamente estos ingredientes, chocaría con vanilla.
RECETAS_VANILLA_SIN_FORMA = {
    "azúcar (caña)": ["minecraft:sugar_cane"],
    "azúcar (miel)": ["minecraft:honey_bottle"],
    "estofado de hongos": ["minecraft:bowl", "minecraft:brown_mushroom", "minecraft:red_mushroom"],
    "ojo de araña fermentado": ["minecraft:spider_eye", "minecraft:brown_mushroom", "minecraft:sugar"],
    "pastel de calabaza": ["minecraft:pumpkin", "minecraft:sugar", "minecraft:egg"],
    "semillas de calabaza": ["minecraft:pumpkin"],
    "semillas de melón": ["minecraft:melon_slice"],
    "semillas de betabel": ["minecraft:beetroot"],
    "alga seca (desde bloque)": ["minecraft:dried_kelp_block"],
}
CLAVES_VANILLA = {
    tuple(sorted(Counter(ings).items())): nombre
    for nombre, ings in RECETAS_VANILLA_SIN_FORMA.items()
}


def validar_catalogo(data: object) -> list[str]:
    errores: list[str] = []

    if not isinstance(data, dict):
        return ["La raíz del catálogo debe ser un objeto JSON."]

    version = data.get("version_catalogo")
    if not es_entero(version) or version < 1:
        errores.append("'version_catalogo' debe ser un entero mayor o igual a 1.")

    comidas = data.get("comidas")
    if not isinstance(comidas, list) or len(comidas) == 0:
        errores.append("'comidas' debe ser una lista no vacía.")
        return errores

    ids_vistos: set[str] = set()
    recetas_vistas: dict[tuple[tuple[str, int], ...], str] = {}

    for idx, comida in enumerate(comidas):
        prefijo = f"comidas[{idx}]"
        if not isinstance(comida, dict):
            errores.append(f"{prefijo}: cada entrada debe ser un objeto JSON.")
            continue

        # 1. Campos obligatorios
        for campo in CAMPOS_OBLIGATORIOS:
            if campo not in comida:
                errores.append(f"{prefijo}: falta el campo obligatorio '{campo}'.")

        # 2. ID único y válido
        cid = comida.get("id")
        if "id" in comida:
            if not isinstance(cid, str) or not ID_RE.match(cid):
                errores.append(
                    f"{prefijo}.id: '{cid}' debe contener solo letras minúsculas, números y '_'."
                )
            else:
                prefijo = f"comidas[{cid}]"
                if cid in ids_vistos:
                    errores.append(f"{prefijo}: id duplicado '{cid}'.")
                ids_vistos.add(cid)

        # 3. Nombre localizado
        if "nombre" in comida:
            nombre = comida["nombre"]
            if not isinstance(nombre, dict):
                errores.append(f"{prefijo}.nombre: debe ser un objeto con 'es_mx' y 'en_us'.")
            else:
                for idioma in ("es_mx", "en_us"):
                    texto = nombre.get(idioma)
                    if not isinstance(texto, str) or not texto.strip():
                        errores.append(
                            f"{prefijo}.nombre.{idioma}: debe ser una cadena no vacía."
                        )

        # 4. Ítem base
        if "item_base" in comida:
            validar_item_vanilla(comida["item_base"], f"{prefijo}.item_base", errores)

        # 5. Ingredientes (1 a 9 para mesa de trabajo) y detección de choques
        if "ingredientes" in comida:
            ingredientes = comida["ingredientes"]
            if not isinstance(ingredientes, list) or not (1 <= len(ingredientes) <= 9):
                errores.append(
                    f"{prefijo}.ingredientes: debe ser una lista de entre 1 y 9 ítems."
                )
            else:
                todos_validos = True
                for i_idx, ing in enumerate(ingredientes):
                    antes = len(errores)
                    validar_item_vanilla(
                        ing, f"{prefijo}.ingredientes[{i_idx}]", errores
                    )
                    if len(errores) > antes:
                        todos_validos = False

                if todos_validos and isinstance(cid, str):
                    clave_receta = tuple(sorted(Counter(ingredientes).items()))
                    if clave_receta in CLAVES_VANILLA:
                        errores.append(
                            f"{prefijo}.ingredientes: choca con la receta vanilla '{CLAVES_VANILLA[clave_receta]}'."
                        )
                    if clave_receta in recetas_vistas:
                        otra = recetas_vistas[clave_receta]
                        errores.append(
                            f"{prefijo}.ingredientes: receta duplicada con '{otra}'."
                        )
                    else:
                        recetas_vistas[clave_receta] = cid

        # 6. Hambre y saturación
        if "hambre" in comida:
            hambre = comida["hambre"]
            if not es_entero(hambre) or not (1 <= hambre <= 20):
                errores.append(f"{prefijo}.hambre: debe ser un entero entre 1 y 20.")

        if "saturacion" in comida:
            saturacion = comida["saturacion"]
            if not es_numero(saturacion) or saturacion < 0:
                errores.append(f"{prefijo}.saturacion: debe ser un número mayor o igual a 0.")

        # 7. Siempre comestible
        if "siempre_comestible" in comida:
            if not isinstance(comida["siempre_comestible"], bool):
                errores.append(f"{prefijo}.siempre_comestible: debe ser booleano (true/false).")

        # 8. Efectos
        if "efectos" in comida:
            efectos = comida["efectos"]
            if not isinstance(efectos, list):
                errores.append(f"{prefijo}.efectos: debe ser una lista.")
            else:
                for e_idx, ef in enumerate(efectos):
                    epref = f"{prefijo}.efectos[{e_idx}]"
                    if not isinstance(ef, dict):
                        errores.append(f"{epref}: debe ser un objeto JSON.")
                        continue
                    for campo_ef in ("id", "segundos", "nivel"):
                        if campo_ef not in ef:
                            errores.append(f"{epref}: falta el campo obligatorio '{campo_ef}'.")
                    if "id" in ef:
                        eid = ef["id"]
                        if not isinstance(eid, str) or not NAMESPACED_ID_RE.match(eid):
                            errores.append(
                                f"{epref}.id: '{eid}' debe tener formato 'minecraft:<efecto>'."
                            )
                        elif eid not in EFECTOS_VANILLA_VALIDOS:
                            errores.append(
                                f"{epref}.id: efecto vanilla desconocido o mal escrito: '{eid}'."
                            )
                    if "segundos" in ef:
                        seg = ef["segundos"]
                        if not es_numero(seg) or seg <= 0:
                            errores.append(f"{epref}.segundos: debe ser un número mayor que 0.")
                    if "nivel" in ef:
                        niv = ef["nivel"]
                        if not es_entero(niv) or niv < 1:
                            errores.append(f"{epref}.nivel: debe ser un entero mayor o igual a 1.")

        # 9. Campos opcionales de consumo
        if "segundos_consumo" in comida:
            sc = comida["segundos_consumo"]
            if not es_numero(sc) or sc <= 0:
                errores.append(f"{prefijo}.segundos_consumo: debe ser un número mayor que 0.")
        if "animacion" in comida and comida["animacion"] not in ANIMACIONES_VALIDAS:
            errores.append(
                f"{prefijo}.animacion: '{comida['animacion']}' no es válida; usa una de {sorted(ANIMACIONES_VALIDAS)}."
            )
        if "sonido" in comida:
            son = comida["sonido"]
            if not isinstance(son, str) or not SONIDO_RE.match(son):
                errores.append(f"{prefijo}.sonido: '{son}' debe tener formato 'minecraft:<evento.de.sonido>'.")
        if "max_apilado" in comida:
            ma = comida["max_apilado"]
            if not es_entero(ma) or not (1 <= ma <= 99):
                errores.append(f"{prefijo}.max_apilado: debe ser un entero entre 1 y 99.")
        if "devuelve" in comida:
            validar_item_vanilla(comida["devuelve"], f"{prefijo}.devuelve", errores)

        # 10. Textura
        if "textura" in comida:
            textura = comida["textura"]
            if not isinstance(textura, str) or not TEXTURA_RE.match(textura):
                errores.append(
                    f"{prefijo}.textura: '{textura}' debe ser un nombre PNG válido en minúsculas (ej. 'chilaquiles.png')."
                )

    return errores


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Valida el catálogo de comidas de Sabores de México."
    )
    parser.add_argument(
        "catalogo",
        nargs="?",
        type=Path,
        default=DEFAULT_CATALOG,
        help=f"Ruta al archivo JSON del catálogo (por defecto: {DEFAULT_CATALOG})",
    )
    args = parser.parse_args()

    if not args.catalogo.is_file():
        print(f"ERROR: No se encontró el catálogo en {args.catalogo}", file=sys.stderr)
        return 1

    try:
        data = json.loads(args.catalogo.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: JSON inválido en {args.catalogo}: {exc}", file=sys.stderr)
        return 1

    errores = validar_catalogo(data)
    if errores:
        print(f"Validación fallida ({len(errores)} error(es)):", file=sys.stderr)
        for err in errores:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(data["comidas"])
    print(f"OK: {args.catalogo} es válido ({total} comida(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
