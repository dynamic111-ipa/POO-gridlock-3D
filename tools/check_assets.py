"""
Vérifie l'inventaire cible des assets dans assets/ :
- présence de chaque fichier attendu (✔ / ✘)
- validité des fichiers .glb (en-tête glTF 2.0 + JSON valide + poids)
- présence des 3 maps PBR (_albedo, _normal, _rough) pour chaque texture sol
- résumé X/Y assets présents

Usage :
    python tools/check_assets.py
"""

import json
import pathlib
import struct

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# Liste cible basée sur §3 + convention validée car_01..10 / truck_01..04
EXPECTED_CARS = [
    "Models/cars/car_red.glb",
    *[f"Models/cars/car_{i:02d}.glb" for i in range(1, 11)],
    *[f"Models/cars/truck_{i:02d}.glb" for i in range(1, 5)],
    "Models/cars/car_police.glb",
    "Models/cars/truck_garbage.glb",
    "Models/cars/wheel.glb",
]

EXPECTED_NATURE = [
    "Models/nature/tree_oak_1.glb",
    "Models/nature/tree_oak_2.glb",
    "Models/nature/tree_oak_3.glb",
    "Models/nature/tree_pine_1.glb",
    "Models/nature/tree_pine_2.glb",
    "Models/nature/tree_birch_1.glb",
    "Models/nature/tree_birch_2.glb",
    "Models/nature/bush_1.glb",
    "Models/nature/bush_2.glb",
    "Models/nature/bush_3.glb",
    "Models/nature/fence.glb",
    "Models/nature/fence_corner.glb",
    "Models/nature/fence_gate.glb",
    "Models/nature/flowers_1.glb",
    "Models/nature/flowers_2.glb",
    "Models/nature/flowers_3.glb",
    "Models/nature/rock_1.glb",
    "Models/nature/rock_2.glb",
    "Models/nature/rock_3.glb",
    "Models/nature/grass_tuft.glb",
    "Models/nature/path_stone.glb",
    "Models/nature/bench.glb",
]

EXPECTED_TOWN = [
    *[f"Models/town/house_{i}.glb" for i in range(1, 7)],
    "Models/town/road_straight.glb",
    "Models/town/road_corner.glb",
    "Models/town/road_crossing.glb",
    "Models/town/road_end.glb",
    "Models/town/sidewalk.glb",
    "Models/town/lamp.glb",
    "Models/town/traffic_light.glb",
    "Models/town/sign_1.glb",
    "Models/town/sign_2.glb",
    "Models/town/sign_3.glb",
    "Models/town/bench.glb",
    "Models/town/wall_low.glb",
    "Models/town/crosswalk.glb",
]

GROUND_SETS = ["grass", "asphalt", "paving", "dirt_path", "gravel"]
GROUND_MAPS = ["albedo", "normal", "rough"]

EXPECTED_SKY = [
    "Textures/sky/garden_day.hdr",
    "Textures/sky/town_afternoon.hdr",
]

EXPECTED_SOUNDS = [
    "Sounds/engine_start.wav",
    "Sounds/engine_loop.wav",
    "Sounds/engine_accel.wav",
    "Sounds/brake.wav",
    "Sounds/bump.wav",
    "Sounds/click.wav",
    "Sounds/star.wav",
    "Sounds/win.wav",
    "Sounds/horn.wav",
]

EXPECTED_MUSIC = [
    "Music/menu.ogg",
    "Music/garden.ogg",
    "Music/town.ogg",
    "Music/amb_birds.ogg",
    "Music/amb_city.ogg",
]

EXPECTED_INTERFACE = [
    "Interface/star.png",
    "Interface/star_empty.png",
    "Interface/lock.png",
    "Interface/logo.png",
    "Interface/credits.txt",
    *[
        f"Interface/icons/{name}.png"
        for name in [
            "pause", "restart", "hint", "play", "next",
            "prev", "settings", "sound_on", "sound_off", "home",
        ]
    ],
]

PLACEHOLDER_SOUNDS = {"Sounds/win.wav", "Sounds/bump.wav", "Sounds/brake.wav", "Sounds/horn.wav"}


def check_glb(path: pathlib.Path):
    try:
        data = path.read_bytes()
        if len(data) < 20:
            return False, "fichier trop court"
        magic, version, total_len = struct.unpack_from("<III", data, 0)
        if magic != 0x46546C67:
            return False, f"en-tête invalide (0x{magic:08x})"
        if version != 2:
            return False, f"version glTF {version} != 2"
        clen, ctype = struct.unpack_from("<II", data, 12)
        if ctype != 0x4E4F534A:
            return False, "premier chunk non-JSON"
        json.loads(data[20 : 20 + clen].decode("utf-8"))
        return True, f"{len(data) / 1024.0:.1f} Ko"
    except Exception as exc:
        return False, f"erreur: {exc}"


def main():
    total = 0
    present = 0
    missing_list = []

    def report_group(title, rel_paths):
        nonlocal total, present
        print(f"\n=== {title} ===")
        for rel in rel_paths:
            total += 1
            p = ASSETS / rel
            if p.exists() and p.is_file():
                if p.suffix.lower() == ".glb":
                    ok, info = check_glb(p)
                    if ok:
                        present += 1
                        print(f"  ✔ {rel:42s} ({info})")
                    else:
                        print(f"  ✘ {rel:42s} (GLB INVALIDE : {info})")
                        missing_list.append(rel)
                else:
                    present += 1
                    tag = " [placeholder]" if rel in PLACEHOLDER_SOUNDS else ""
                    sz = p.stat().st_size / 1024.0
                    print(f"  ✔ {rel:42s} ({sz:.1f} Ko){tag}")
            else:
                print(f"  ✘ {rel:42s} (manquant)")
                missing_list.append(rel)

    report_group("Models/cars", EXPECTED_CARS)
    report_group("Models/nature", EXPECTED_NATURE)
    report_group("Models/town", EXPECTED_TOWN)

    # Textures/ground (3 maps obligatoires par jeu : albedo, normal, rough)
    print("\n=== Textures/ground ===")
    for gset in GROUND_SETS:
        maps_ok = []
        for m in GROUND_MAPS:
            rel = f"Textures/ground/{gset}_{m}.jpg"
            total += 1
            p = ASSETS / rel
            if p.exists():
                present += 1
                maps_ok.append(m)
                print(f"  ✔ {rel:42s} ({p.stat().st_size / 1024.0:.1f} Ko)")
            else:
                print(f"  ✘ {rel:42s} (manquant)")
                missing_list.append(rel)
        ao = ASSETS / f"Textures/ground/{gset}_ao.jpg"
        if ao.exists():
            print(f"  ✔ Textures/ground/{gset}_ao.jpg            ({ao.stat().st_size / 1024.0:.1f} Ko) [AO bonus]")
        if len(maps_ok) != 3:
            print(f"    -> Jeu '{gset}' incomplet ({len(maps_ok)}/3 maps)")

    report_group("Textures/sky", EXPECTED_SKY)
    report_group("Sounds", EXPECTED_SOUNDS)
    report_group("Music", EXPECTED_MUSIC)
    report_group("Interface", EXPECTED_INTERFACE)

    # Check fonts (.ttf)
    total += 1
    fonts_dir = ASSETS / "Interface" / "fonts"
    ttf_files = list(fonts_dir.glob("*.ttf")) if fonts_dir.exists() else []
    print("\n=== Interface/fonts ===")
    if ttf_files:
        present += 1
        print(f"  ✔ Interface/fonts/ ({len(ttf_files)} .ttf : {', '.join(f.name for f in ttf_files)})")
    else:
        print("  ✘ Interface/fonts/*.ttf                    (manquant)")
        missing_list.append("Interface/fonts/*.ttf")

    print("\n" + "=" * 54)
    print(f"RÉSUMÉ : {present}/{total} assets présents ({len(missing_list)} manquants)")
    print("=" * 54)


if __name__ == "__main__":
    main()
