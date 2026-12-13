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
        "minecraft:custom_data": {
            "sabores_id": cid,
        },
        "minecraft:food": {
            "nutrition": comida["hambre"],
            "saturation": comida["saturacion"],
            "can_always_eat": comida["siempre_comestible"],
        },
    }

    efectos = comida.get("efectos", [])
    consumible: dict[str, object] = {}
    if "segundos_consumo" in comida:
        consumible["consume_seconds"] = comida["segundos_consumo"]
    if "animacion" in comida:
        consumible["animation"] = comida["animacion"]
    if "sonido" in comida:
        consumible["sound"] = comida["sonido"]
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

        consumible["on_consume_effects"] = [
            {
                "type": "minecraft:apply_effects",
                "effects": lista_efectos,
            }
        ]
    if consumible:
        componentes["minecraft:consumable"] = consumible

    if "max_apilado" in comida:
        componentes["minecraft:max_stack_size"] = comida["max_apilado"]
    if "devuelve" in comida:
        componentes["minecraft:use_remainder"] = {"id": comida["devuelve"], "count": 1}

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


def icono_comida(comida: dict, tiene_textura: bool) -> dict:
    icono: dict[str, object] = {"id": comida["item_base"]}
    if tiene_textura:
        icono["components"] = {"minecraft:item_model": f"{NAMESPACE}:{comida['id']}"}
    return icono


def criterio_comer(cid: str) -> dict:
    return {
        "trigger": "minecraft:consume_item",
        "conditions": {
            "item": {
                "predicates": {
                    "minecraft:custom_data": {
                        "sabores_id": cid,
                    }
                }
            }
        },
    }


def construir_logros(
    comidas: list[dict], texturas_disponibles: dict[str, bool]
) -> tuple[dict[str, dict], dict[str, str], dict[str, str]]:
    por_id = {c["id"]: c for c in comidas}
    chilaquiles = por_id.get("chilaquiles", comidas[0])
    pozole = por_id.get("pozole", comidas[-1])

    criterios_todos = {f"comer_{c['id']}": criterio_comer(c["id"]) for c in comidas}
    claves_criterios = list(criterios_todos.keys())

    es_mx = {
        f"advancement.{NAMESPACE}.root.title": "Sabores de México",
        f"advancement.{NAMESPACE}.root.description": "Prueba tu primer platillo mexicano.",
        f"advancement.{NAMESPACE}.que_picoso.title": "¡Qué Picoso!",
        f"advancement.{NAMESPACE}.que_picoso.description": "Come unos chilaquiles y resiste el calor.",
        f"advancement.{NAMESPACE}.banquete_mexicano.title": "Banquete Mexicano",
        f"advancement.{NAMESPACE}.banquete_mexicano.description": "Prueba todos los platillos de Sabores de México.",
    }
    en_us = {
        f"advancement.{NAMESPACE}.root.title": "Flavors of Mexico",
        f"advancement.{NAMESPACE}.root.description": "Taste your first Mexican dish.",
        f"advancement.{NAMESPACE}.que_picoso.title": "So Spicy!",
        f"advancement.{NAMESPACE}.que_picoso.description": "Eat chilaquiles and resist the heat.",
        f"advancement.{NAMESPACE}.banquete_mexicano.title": "Mexican Feast",
        f"advancement.{NAMESPACE}.banquete_mexicano.description": "Taste every dish in Sabores de México.",
    }

    logros: dict[str, dict] = {
        "root": {
            "display": {
                "icon": icono_comida(
                    chilaquiles, texturas_disponibles.get(chilaquiles["id"], False)
                ),
                "title": {
                    "translate": f"advancement.{NAMESPACE}.root.title",
                    "fallback": es_mx[f"advancement.{NAMESPACE}.root.title"],
                },
                "description": {
                    "translate": f"advancement.{NAMESPACE}.root.description",
                    "fallback": es_mx[f"advancement.{NAMESPACE}.root.description"],
                },
                "background": "minecraft:gui/advancements/backgrounds/husbandry",
                "frame": "task",
                "show_toast": True,
                "announce_to_chat": True,
                "hidden": False,
            },
            "criteria": criterios_todos,
            "requirements": [claves_criterios],
        },
        "que_picoso": {
            "parent": f"{NAMESPACE}:root",
            "display": {
                "icon": icono_comida(
                    chilaquiles, texturas_disponibles.get(chilaquiles["id"], False)
                ),
                "title": {
                    "translate": f"advancement.{NAMESPACE}.que_picoso.title",
                    "fallback": es_mx[f"advancement.{NAMESPACE}.que_picoso.title"],
                },
                "description": {
                    "translate": f"advancement.{NAMESPACE}.que_picoso.description",
                    "fallback": es_mx[f"advancement.{NAMESPACE}.que_picoso.description"],
                },
                "frame": "task",
                "show_toast": True,
                "announce_to_chat": True,
                "hidden": False,
            },
            "criteria": {
                "comer_chilaquiles": criterio_comer(chilaquiles["id"]),
            },
        },
        "banquete_mexicano": {
            "parent": f"{NAMESPACE}:root",
            "display": {
                "icon": icono_comida(
                    pozole, texturas_disponibles.get(pozole["id"], False)
                ),
                "title": {
                    "translate": f"advancement.{NAMESPACE}.banquete_mexicano.title",
                    "fallback": es_mx[f"advancement.{NAMESPACE}.banquete_mexicano.title"],
                },
                "description": {
                    "translate": f"advancement.{NAMESPACE}.banquete_mexicano.description",
                    "fallback": es_mx[
                        f"advancement.{NAMESPACE}.banquete_mexicano.description"
                    ],
                },
                "frame": "challenge",
                "show_toast": True,
                "announce_to_chat": True,
                "hidden": False,
            },
            "criteria": criterios_todos,
            "requirements": [[clave] for clave in claves_criterios],
            "rewards": {
                "experience": 100,
            },
        },
    }
    return logros, es_mx, en_us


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
    texturas_disponibles: dict[str, bool] = {}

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
            texturas_disponibles[cid] = tiene_textura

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

        # Data pack: logros (advancements)
        logros, logros_es_mx, logros_en_us = construir_logros(
            comidas, texturas_disponibles
        )
        for lid, contenido in logros.items():
            dp_zip.writestr(
                f"data/{NAMESPACE}/advancement/{lid}.json", to_json(contenido)
            )
        lang_es_mx.update(logros_es_mx)
        lang_en_us.update(logros_en_us)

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
