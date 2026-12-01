#!/usr/bin/env python3
"""Extract Suikoden I HD Remaster character growth data from a Steam install.

Install dependencies with:
  python3 -m pip install -r src/scripts/suikoden/suikoden-1/requirements.txt
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct
import sys
from typing import Any

from PIL import Image

from weapon_data import DEFAULT_WEAPON_IDS, WEAPONS

try:
    import UnityPy
    from UnityPy import config as unity_config
    import addressablestools as addressables
except ImportError as error:
    raise SystemExit(
        "Missing datamining dependencies. Run: "
        f"{sys.executable} -m pip install -r "
        "src/scripts/suikoden/suikoden-1/requirements.txt"
    ) from error


UNITY_VERSION = "2022.3.28f1"
DEFAULT_OUTPUT = Path("src/lib/data/suikoden/suikoden-1/characters.json")
DEFAULT_STATS = Path(__file__).with_name("default-stats.json")
DEFAULT_PORTRAIT_DIR = Path("static/data/suikoden/suikoden-1/portraits")
DEFAULT_STEAM_PATHS = (
    Path.home() / ".local/share/Steam/steamapps/common/Suikoden I and II HD Remaster",
    Path.home() / ".steam/steam/steamapps/common/Suikoden I and II HD Remaster",
)
STAT_KEYS = ("power", "skill", "defense", "speed", "magic", "luck")
RUNE_NAMES = {
    1: "Soul Eater",
    3: "Water Rune",
    4: "Wind Rune",
    5: "Lightning Rune",
    6: "Earth Rune",
    7: "Resurrection Rune",
    8: "Boar Rune",
    9: "Shrike Rune",
    10: "Falcon Rune",
    11: "Blaze Rune",
    12: "Gadget Rune",
    14: "Double-Jab Rune",
    16: "Counter Rune",
    18: "Haziness Rune",
    27: "Rage Rune",
    29: "Cyclone Rune",
    30: "Mother Earth Rune",
    31: "Thunder Rune",
    32: "Soul Eater",
    33: "True Holy Rune",
}
RUNE_DESCRIPTIONS = {
    1: "A True Rune whose powers awaken as the story progresses.",
    3: "Allows the bearer to use Water magic.",
    4: "Allows the bearer to use Wind magic.",
    5: "Allows the bearer to use Lightning magic.",
    6: "Allows the bearer to use Earth magic.",
    7: "Allows the bearer to use Resurrection magic.",
    8: "Deals 2× damage, but leaves the user unbalanced.",
    9: "Deals 2× damage.",
    10: "Deals 3× damage.",
    11: "Deals 2× damage.",
    12: "Deals 1.5× damage.",
    14: "Allows the bearer to attack twice.",
    16: "Increases the bearer's counterattack rate.",
    18: "Lowers the enemy's hit rate.",
    27: "Allows the bearer to use advanced Fire magic.",
    29: "Allows the bearer to use advanced Wind magic.",
    30: "Allows the bearer to use advanced Earth magic.",
    31: "Allows the bearer to use advanced Lightning magic.",
    32: "A True Rune whose powers awaken as the story progresses.",
    33: "Allows the party to move faster.",
}
DEFAULT_RUNE_IDS = {
    0: 6, 6: 8, 8: 1, 10: 3, 13: 11, 17: 5, 18: 7, 23: 9, 26: 4, 36: 10,
    39: 12, 48: 27, 49: 31, 52: 16, 56: 6, 59: 30, 62: 5, 64: 29,
    66: 14, 75: 33, 91: 18, 108: 32, 109: 4,
}
DISPLAY_NAMES = {8: "Hero"}
LOCKED_RUNE_CHARACTER_IDS = {
    6, 8, 13, 18, 23, 36, 39, 48, 49, 59, 62, 75, 91, 108, 109,
}
# Ws_face_c.FACE_ID_CONVERT_TABLE, extracted from the installed executable.
FACE_ID_TABLE = (
    40, 49, 62, 71, 75, 90, 95, 101, 105, 107, 108, 41, 44, 45, 48, 50, 53, 56, 57, 58,
    60, 65, 69, 72, 5, 79, 83, 2, 87, 91, 98, 106, 111, 113, 4, 114, 115, 116, 117, 68,
    73, 80, 63, 76, 3, 74, 23, 100, 43, 64, 7, 82, 89, 77, 103, 55, 81, 9, 20, 66,
    8, 93, 110, 67, 52, 59, 54, 47, 97, 88, 84, 86, 92, 46, 51, 109, 85, 0, 1, 6,
    61, 78, 10, 11, 12, 13, 14, 15, 16, 17, 18, 70, 104, 19, 21, 102, 22, 24, 25, 26,
    27, 42, 99, 28, 29, 30, 31, 96, 112, 94, 36, 119, 120, 121, 122, 38, 65535, 123,
    124, 65535, 65535, 125, 65535, 126, 65535, 65535, 65535, 65535, 65535, 65535, 65535,
    65535, 65535, 65535, 65535, 65535, 65535, 65535, 65535, 125, 127, 39, 65535, 65535,
    65535, 65535, 65535, 65535, 65535, 65535, 128, 65535, 65535, 65535, 65535, 65535,
    65535, 129, 65535, 65535, 65535, 65535, 65535, 65535, 65535, 32, 33, 34, 35, 37,
)
TABLE_LENGTH = 48
TABLE_SIGNATURES = {
    "hp": (
        835, 1472, 984, 1145, 1632, 984, 1441, 1856, 1115, 1805, 2048, 1181, 2021, 2304, 1115,
        2236, 2624, 1115, 2613, 2816, 1115, 2991, 3008, 1181, 3368, 3328, 1247, 5052, 1280, 1312,
    ),
    "stats": (
        242, 172, 98, 336, 224, 124, 431, 288, 144, 525, 364, 144, 646, 435, 144,
        741, 499, 157, 835, 563, 177, 970, 614, 216, 1118, 672, 249, 1682, 420, 196,
    ),
}
WEAPON_ATTACK_SIGNATURE = (
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    5, 7, 9, 12, 20, 25, 32, 39, 47, 57, 68, 91, 103, 117, 136, 158,
)
WEAPON_ATTACK_TABLE_COUNT = 11
WEAPON_LEVEL_COUNT = 16


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--game-dir",
        type=Path,
        help="Steam install directory (auto-detected on Linux when omitted)",
    )
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--portrait-dir", type=Path, default=DEFAULT_PORTRAIT_DIR)
    return parser.parse_args()


def find_game_dir(explicit_path: Path | None) -> Path:
    candidates = [explicit_path] if explicit_path else list(DEFAULT_STEAM_PATHS)
    for candidate in candidates:
        if candidate and (candidate / "GameAssembly.dll").is_file():
            return candidate.resolve()
    checked = "\n".join(f"  - {candidate}" for candidate in candidates if candidate)
    raise SystemExit(f"Could not find the Steam game install. Checked:\n{checked}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def extract_growth_table(metadata: bytes, signature: tuple[int, ...], name: str) -> list[int]:
    needle = struct.pack(f"<{len(signature)}i", *signature)
    offsets: list[int] = []
    start = 0
    while (offset := metadata.find(needle, start)) >= 0:
        offsets.append(offset)
        start = offset + 1
    candidates = {
        struct.unpack_from(f"<{TABLE_LENGTH}i", metadata, offset)
        for offset in offsets
    }
    if len(candidates) != 1:
        raise RuntimeError(
            f"Expected one unique {name} growth table, found {len(candidates)} across {len(offsets)} signatures"
        )
    return list(candidates.pop())


def extract_weapon_attack_tables(metadata: bytes) -> list[list[int]]:
    needle = struct.pack(f"<{len(WEAPON_ATTACK_SIGNATURE)}H", *WEAPON_ATTACK_SIGNATURE)
    offsets = []
    start = 0
    while (offset := metadata.find(needle, start)) >= 0:
        offsets.append(offset)
        start = offset + 1
    tables = {
        struct.unpack_from(
            f"<{WEAPON_ATTACK_TABLE_COUNT * WEAPON_LEVEL_COUNT}H", metadata, offset
        )
        for offset in offsets
    }
    if len(tables) != 1:
        raise RuntimeError(f"Expected one weapon attack table, found {len(tables)}")
    values = list(tables.pop())
    return [
        values[start:start + WEAPON_LEVEL_COUNT]
        for start in range(0, len(values), WEAPON_LEVEL_COUNT)
    ]


def breakpoints(growth_type: int, *, hp: bool) -> tuple[tuple[int, int], ...]:
    if hp:
        return ((2, 19), (20, 59), (60, 99))
    if growth_type in (9, 10):
        return ((2, 14), (15, 59), (60, 99))
    if growth_type == 14:
        return ((2, 59), (60, 79), (80, 99))
    return ((2, 19), (20, 59), (60, 99))


def possible_gain(base: int, random_ceiling: int) -> dict[str, int | float]:
    gains = [(base + roll) // 256 for roll in range(random_ceiling + 1)]
    counts = Counter(gains)
    return {
        "min": min(gains),
        "max": max(gains),
        "average": round(sum(gains) / len(gains), 6),
        "outcomes": [
            {"value": value, "count": count}
            for value, count in sorted(counts.items())
        ],
    }


def build_profiles(table: list[int], *, hp: bool) -> list[dict[str, Any]]:
    random_ceiling = 511 if hp else 255
    profiles = []
    for growth_type in range(16):
        ranges = breakpoints(growth_type, hp=hp)
        bands = []
        for band, (minimum_level, maximum_level) in enumerate(ranges):
            bands.append(
                {
                    "levels": {"min": minimum_level, "max": maximum_level},
                    "gain": possible_gain(table[growth_type * 3 + band], random_ceiling),
                }
            )
        profiles.append({"type": growth_type, "bands": bands})
    return profiles


def bundle_directory(game_dir: Path) -> Path:
    return (
        game_dir
        / "Suikoden I and II HD Remaster_Data"
        / "StreamingAssets"
        / "aa"
        / "StandaloneWindows64"
    )


def load_catalog(game_dir: Path):
    catalog_path = (
        game_dir / "Suikoden I and II HD Remaster_Data" / "StreamingAssets" / "aa" / "catalog.json"
    )
    return catalog_path, addressables.parse_json(catalog_path.read_text(encoding="utf-8"))


def dependency_bundles(catalog, dependency_key: str, root: Path) -> list[Path]:
    paths = [root / location.primary_key for location in catalog.locate(dependency_key)]
    missing = [path for path in paths if not path.is_file()]
    if missing:
        raise RuntimeError(f"Missing Addressables bundle: {missing[0]}")
    return paths


def load_english_strings(catalog, root: Path) -> dict[int, str]:
    location = catalog.locate("gsd1-text-text_gsd1_en")[0]
    environment = UnityPy.load(
        *map(str, dependency_bundles(catalog, location.dependency_key, root))
    )
    text_asset = next(obj.read() for obj in environment.objects if obj.type.name == "TextAsset")
    payload = json.loads(text_asset.m_Script)
    return {entry["id"]: entry["text"] for entry in payload["textList"]}


def extract_characters(catalog, root: Path, strings: dict[int, str]) -> list[dict[str, Any]]:
    player_locations = catalog.locate("gsd1-classic-player")
    dependency_key = player_locations[0].dependency_key
    environment = UnityPy.load(*map(str, dependency_bundles(catalog, dependency_key, root)))
    characters = []
    for obj in environment.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            data = obj.read_typetree()
        except Exception:
            continue
        if "chara_id" not in data or "seicho_type" not in data:
            continue
        string_id = int(data["chara_name"]) & 0xFFFF
        game_id = int(data["chara_id"])
        face_id = FACE_ID_TABLE[game_id]
        slug = str(data["m_Name"])
        rune_id = DEFAULT_RUNE_IDS.get(game_id)
        characters.append(
            {
                "id": slug,
                "gameId": game_id,
                "faceId": face_id,
                "name": DISPLAY_NAMES.get(game_id, strings.get(string_id, slug.upper())),
                "nameStringId": string_id,
                "portrait": f"/data/suikoden/suikoden-1/portraits/{game_id:03}.png",
                "rune": (
                    {
                        "id": rune_id,
                        "name": RUNE_NAMES[rune_id],
                        "description": RUNE_DESCRIPTIONS[rune_id],
                        "removable": game_id not in LOCKED_RUNE_CHARACTER_IDS,
                    }
                    if rune_id is not None
                    else None
                ),
            }
        )
    if len(characters) != len(player_locations):
        raise RuntimeError(
            f"Expected {len(player_locations)} PLAYER_DATA records, extracted {len(characters)}"
        )
    return sorted(characters, key=lambda character: (character["name"].casefold(), character["gameId"]))


def extract_portraits(catalog, root: Path, characters: list[dict[str, Any]], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    portrait_locations = {}
    bundle_paths: set[Path] = set()
    for character in characters:
        key = f"gsd1-hd-face-fp_gsd1_{character['faceId']:03}"
        location = next(
            location for location in catalog.locate(key)
            if location.type.class_name == "UnityEngine.Sprite"
        )
        sprite_name = f"fp_gsd1_{character['faceId']:03}"
        portrait_locations[sprite_name] = output_dir / f"{character['gameId']:03}.png"
        bundle_paths.update(dependency_bundles(catalog, location.dependency_key, root))

    environment = UnityPy.load(*map(str, sorted(bundle_paths)))
    extracted = set()
    for obj in environment.objects:
        if obj.type.name != "Sprite":
            continue
        sprite = obj.read()
        destination = portrait_locations.get(sprite.m_Name)
        if destination:
            image = sprite.image
            content_bounds = image.getchannel("A").getbbox()
            if content_bounds:
                image = image.crop(content_bounds)
            image.thumbnail((128, 128), Image.Resampling.LANCZOS)
            image.save(destination, optimize=True)
            extracted.add(sprite.m_Name)

    if extracted != set(portrait_locations):
        missing_names = sorted(set(portrait_locations) - extracted)
        raise RuntimeError(f"Missing portrait sprites: {', '.join(missing_names)}")


def apply_default_stats(characters: list[dict[str, Any]]) -> None:
    defaults = json.loads(DEFAULT_STATS.read_text(encoding="utf-8"))
    by_game_id = {record["gameId"]: record for record in defaults}
    character_ids = {character["gameId"] for character in characters}
    if len(by_game_id) != len(defaults) or set(by_game_id) != character_ids:
        raise RuntimeError("Default-stat records do not match the installed game's character IDs")

    for character in characters:
        record = by_game_id[character["gameId"]]
        raw_types = record["growthTypes"]
        if record["level"] != 1 or len(record["stats"]) != 6 or len(raw_types) != 7:
            raise RuntimeError(f"Invalid default-stat record for game ID {character['gameId']}")
        character["baseLevel"] = record["level"]
        character["base"] = {
            "hp": record["hp"],
            **dict(zip(STAT_KEYS, record["stats"], strict=True)),
        }
        character["growthTypes"] = dict(zip(STAT_KEYS, raw_types[:6], strict=True))
        character["hpGrowthType"] = raw_types[0]
        character["rawGrowthTypes"] = raw_types


def apply_weapon_data(
    characters: list[dict[str, Any]], attack_tables: list[list[int]]
) -> None:
    character_ids = {character["gameId"] for character in characters}
    if set(DEFAULT_WEAPON_IDS) != character_ids:
        raise RuntimeError("Default weapon records do not match the installed game's character IDs")

    for character in characters:
        weapon_id = DEFAULT_WEAPON_IDS[character["gameId"]]
        names, name_levels, attack_table, attack_range = WEAPONS[weapon_id]
        character["weapon"] = {
            "id": weapon_id,
            "range": attack_range,
            "names": list(names),
            "nameLevels": list(name_levels),
            "attack": attack_tables[attack_table],
        }


def main() -> None:
    args = parse_args()
    game_dir = find_game_dir(args.game_dir)
    data_dir = game_dir / "Suikoden I and II HD Remaster_Data"
    metadata_path = data_dir / "il2cpp_data" / "Metadata" / "global-metadata.dat"
    metadata = metadata_path.read_bytes()
    tables = {
        name: extract_growth_table(metadata, signature, name)
        for name, signature in TABLE_SIGNATURES.items()
    }
    weapon_attack_tables = extract_weapon_attack_tables(metadata)

    unity_config.FALLBACK_UNITY_VERSION = UNITY_VERSION
    catalog_path, catalog = load_catalog(game_dir)
    bundles = bundle_directory(game_dir)
    strings = load_english_strings(catalog, bundles)
    characters = extract_characters(catalog, bundles, strings)
    apply_default_stats(characters)
    apply_weapon_data(characters, weapon_attack_tables)
    extract_portraits(catalog, bundles, characters, args.portrait_dir)

    output = {
        "game": "Suikoden I HD Remaster",
        "source": {
            "kind": "installed-game",
            "platform": "Steam",
            "unityVersion": UNITY_VERSION,
            "catalogSha256": sha256(catalog_path),
            "metadataSha256": sha256(metadata_path),
            "note": (
                "Names and IDs come from the installed remaster's Addressables. Level-1 defaults, actual "
                "growth types, growth tables, weapons, ranges, and weapon attack values were extracted "
                "from its IL2CPP executable and metadata."
            ),
        },
        "mechanics": {
            "statOrder": list(STAT_KEYS),
            "hpUsesPowerGrowthType": True,
            "note": (
                "The game stores seven growth bytes, but its level-up routine uses bytes 0-5 for the six "
                "stats and reuses byte 0 for HP. The seventh serialized byte is retained only in rawGrowthTypes."
            ),
        },
        "profiles": {
            "hp": build_profiles(tables["hp"], hp=True),
            "stats": build_profiles(tables["stats"], hp=False),
        },
        "characters": characters,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(characters)} characters to {args.output}")


if __name__ == "__main__":
    main()
