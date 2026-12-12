#!/usr/bin/env python3
"""Genera el data pack y el resource pack ZIP de Sabores de México (Java 26.4)."""

from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

from validar import DEFAULT_CATALOG, validar_catalogo

ROOT_DIR = Path(__file__).resolve().parent.parent
ARTE_DIR = ROOT_DIR / "arte"
DIST_DIR = ROOT_DIR / "dist"

NAMESPACE = "sabores"
DATAPACK_FORMAT = 129
RESOURCEPACK_FORMAT = 104

DATAPACK_ZIP = DIST_DIR / "sabores_mexico_datapack.zip"
RESOURCEPACK_ZIP = DIST_DIR / "sabores_mexico_resources.zip"


def to_json(obj: object) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def construir_receta(comida: dict, tiene_textura: bool) -> dict:
    cid = comida["id"]
    componentes: dict[str, object] = {
        "minecraft:item_name": {
            "translate": f"item.{NAMESPACE}.{cid}",
            "fallback": comida["nombre"]["es_mx"],
        },
        "minecraft:food": {
            "nutrition": comida["hambre"],
            "saturation": comida["saturacion"],
            "can_always_eat": comida["siempre_comestible"],
        },
    }

    efectos = comida.get("efectos", [])
    if efectos:
        lista_efectos = []
        for ef in efectos:
            entrada: dict[str, object] = {
                "id": ef["id"],
                "duration": int(round(ef["segundos"] * 20)),
            }
            if ef["nivel"] > 1:
                entrada["amplifier"] = ef["nivel"] - 1
            lista_efectos.append(entrada)

        componentes["minecraft:consumable"] = {
            "on_consume_effects": [
                {
                    "type": "minecraft:apply_effects",
                    "effects": lista_efectos,
                }
            ]
        }

    if tiene_textura:
        componentes["minecraft:item_model"] = f"{NAMESPACE}:{cid}"

    return {
        "type": "minecraft:crafting_shapeless",
        "ingredients": comida["ingredientes"],
        "result": {
            "id": comida["item_base"],
            "count": 1,
            "components": componentes,
        },
    }


def construir_modelo_item(cid: str) -> dict:
    return {
        "parent": "minecraft:item/generated",
        "textures": {
            "layer0": f"{NAMESPACE}:item/{cid}",
        },
    }


def construir_definicion_item(cid: str) -> dict:
    return {
        "model": {
            "type": "minecraft:model",
            "model": f"{NAMESPACE}:item/{cid}",
        }
    }


def main() -> int:
    if not DEFAULT_CATALOG.is_file():
        print(f"ERROR: No se encontró {DEFAULT_CATALOG}", file=sys.stderr)
        return 1

    try:
        catalogo = json.loads(DEFAULT_CATALOG.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: JSON inválido en {DEFAULT_CATALOG}: {exc}", file=sys.stderr)
        return 1

    errores = validar_catalogo(catalogo)
    if errores:
        print("ERROR: El catálogo tiene errores. Ejecuta validar.py para más detalles:", file=sys.stderr)
        for err in errores:
            print(f"  - {err}", file=sys.stderr)
        return 1

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    comidas = catalogo["comidas"]

    lang_es_mx: dict[str, str] = {}
    lang_en_us: dict[str, str] = {}
    texturas_faltantes: list[str] = []

    dp_pack_mcmeta = {
        "pack": {
            "description": "Sabores de México",
            "min_format": DATAPACK_FORMAT,
            "max_format": DATAPACK_FORMAT,
        }
    }

    rp_pack_mcmeta = {
        "pack": {
            "description": "Sabores de México — Texturas y modelos",
            "min_format": RESOURCEPACK_FORMAT,
            "max_format": RESOURCEPACK_FORMAT,
        }
    }

    with (
        zipfile.ZipFile(DATAPACK_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as dp_zip,
        zipfile.ZipFile(RESOURCEPACK_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as rp_zip,
    ):
        dp_zip.writestr("pack.mcmeta", to_json(dp_pack_mcmeta))
        rp_zip.writestr("pack.mcmeta", to_json(rp_pack_mcmeta))

        for comida in comidas:
            cid = comida["id"]
            ruta_textura = ARTE_DIR / comida["textura"]
            tiene_textura = ruta_textura.is_file()

            # Idiomas
            clave_nombre = f"item.{NAMESPACE}.{cid}"
            lang_es_mx[clave_nombre] = comida["nombre"]["es_mx"]
            lang_en_us[clave_nombre] = comida["nombre"]["en_us"]

            # Data pack: receta
            receta = construir_receta(comida, tiene_textura=tiene_textura)
            dp_zip.writestr(f"data/{NAMESPACE}/recipe/{cid}.json", to_json(receta))

            # Resource pack: textura, modelo y definición de ítem (solo si existe el PNG en arte/)
            if tiene_textura:
                rp_zip.write(ruta_textura, f"assets/{NAMESPACE}/textures/item/{cid}.png")
                rp_zip.writestr(
                    f"assets/{NAMESPACE}/models/item/{cid}.json",
                    to_json(construir_modelo_item(cid)),
                )
                rp_zip.writestr(
                    f"assets/{NAMESPACE}/items/{cid}.json",
                    to_json(construir_definicion_item(cid)),
                )
            else:
                texturas_faltantes.append(comida["textura"])

        rp_zip.writestr(f"assets/{NAMESPACE}/lang/es_mx.json", to_json(lang_es_mx))
        rp_zip.writestr(f"assets/{NAMESPACE}/lang/en_us.json", to_json(lang_en_us))

    print(f"Generado data pack:     {DATAPACK_ZIP}")
    print(f"Generado resource pack: {RESOURCEPACK_ZIP}")
    if texturas_faltantes:
        print(
            f"Aviso: {len(texturas_faltantes)} textura(s) aún no existen en arte/ "
            f"({', '.join(texturas_faltantes)}); se omitió item_model hasta que se agreguen."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
