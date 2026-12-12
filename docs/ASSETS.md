# Documentation des assets — Gridlock 3D

## 1. Arborescence finale dans `assets/`

```text
assets/
├── Interface/
│   ├── credits.txt
│   ├── lock.png                (128×128 RGBA)
│   ├── logo.png                (900×260 RGBA)
│   ├── star.png                (128×128 RGBA)
│   ├── star_empty.png          (128×128 RGBA)
│   └── icons/                  (10 icônes 128×128 RGBA : home, hint, next, pause, play, prev, restart, settings, sound_off, sound_on)
├── Levels/
│   ├── garden/                 (prévu pour level-01.lvl … level-10.lvl)
│   └── town/                   (prévu pour level-11.lvl … level-20.lvl)
├── Models/
│   ├── cars/                   (car_red.glb, car_01..10.glb, truck_01..04.glb)
│   ├── nature/                 (tree_oak_1..2.glb, tree_pine_1.glb, bush_1..3.glb, flowers_1..3.glb, rock_1..3.glb, grass_tuft.glb, bench.glb)
│   └── town/                   (house_1..6.glb, road_straight.glb, road_corner.glb, road_crossing.glb, sidewalk.glb, traffic_light.glb, sign_1.glb, bench.glb, wall_low.glb)
├── Music/
│   ├── menu.ogg                ("Carefree" — Kevin MacLeod, CC-BY 4.0)
│   ├── garden.ogg              ("Ascending the Vale" — Kevin MacLeod, CC-BY 4.0)
│   ├── town.ogg                ("Local Forecast - Elevator" — Kevin MacLeod, CC-BY 4.0)
│   ├── amb_birds.ogg           (boucle 30 s — Jardin)
│   └── amb_city.ogg            (boucle 30 s — Ville)
├── Sounds/
│   ├── click.wav               (mono 44,1 kHz, ~0,04 s)
│   ├── engine_start.wav        (mono 44,1 kHz, 2,46 s)
│   ├── engine_loop.wav         (mono 44,1 kHz, boucle 4,00 s)
│   ├── engine_accel.wav        (mono 44,1 kHz, 2,40 s)
│   ├── star.wav                (mono 44,1 kHz, 1,37 s)
│   ├── win.wav                 [PLACEHOLDER synthétique]
│   ├── bump.wav                [PLACEHOLDER synthétique]
│   ├── brake.wav               [PLACEHOLDER synthétique]
│   └── horn.wav                [PLACEHOLDER synthétique]
└── Textures/
    ├── ground/                 (paving_albedo.jpg, paving_normal.jpg, paving_rough.jpg, paving_ao.jpg — 2048×2048)
    └── sky/                    (garden_day.hdr — 2048×1024 équirectangulaire)
```

---

## 2. Conventions générales

- **Nommage** : minuscules, underscores `_`, aucun espace, aucun accent.
- **Système de coordonnées jME / glTF** :
  - `+Y` = haut (tous les modèles convertis ont été centrés en X/Z et posés au sol à `minY = 0.000`).
  - `+Z` = avant des véhicules (`VehicleFactory` peut ainsi utiliser la même orientation de base pour tous les véhicules).
  - `+X` / `-X` = côtés gauche / droite.
- **Poids & triangles** : tous les véhicules sont décimés à **12 000 triangles** (< 20 000) avec textures **1024×1024** JPEG intégrées (~733 à 885 Ko par `.glb`).
- **Matériaux des véhicules** : les modèles du pack *Retro Vehicles* (générés par IA) possèdent **un seul matériau PBR unifié** (`baseColorTexture`, `normalTexture`, `metallicRoughnessTexture`). Les phares avant et feux arrière ne sont pas des sous-maillages séparés : dans `VehicleNode` / `VehicleFactory`, placer des `SpotLight`/`PointLight` ou petits quads émissifs aux coordonnées locales ci-dessous.

---

## 3. Catalogue des véhicules (`assets/Models/cars/`)

> **Pack d'origine** : *Retro Vehicles: 50 Cars, Vans and Utility Truck 3D Models* par **spajx123c** (itch.io) — *licence non précisée, usage pédagogique, modèles générés par IA*.

| Fichier final | Description | Nom d'origine | Catégorie | Dimensions (l×H×L = X×Y×Z) | Tris / Poids | Axe avant | Rotation correction | Phares avant (x, y, z) | Feux arrière (x, y, z) |
|---|---|---|---|---|---:|---|---|---|---|
| `car_red.glb` | Coupé GT rouge vif (TargetCar) | `032_fastback_grand_tourer.glb` | **Cible** (2 cases) | 0,492 × 0,359 × 1,153 | 12 000 / 799 Ko | `+Z` | `0°` | `(±0,18, 0,16, +0,56)` | `(±0,18, 0,18, -0,56)` |
| `car_01.glb` | Berline carrée bleu marine | `005_square_executive_sedan.glb` | Voiture (2 cases) | 0,492 × 0,382 × 1,147 | 12 000 / 834 Ko | `+Z` | `0°` | `(±0,18, 0,17, +0,56)` | `(±0,18, 0,19, -0,56)` |
| `car_02.glb` | Coupé sport jaune vif | `003_wedge_sport_coupe.glb` | Voiture (2 cases) | 0,546 × 0,341 × 1,120 | 12 000 / 762 Ko | `+Z` | `0°` | `(±0,20, 0,14, +0,55)` | `(±0,20, 0,18, -0,55)` |
| `car_03.glb` | Roadster vert foncé | `031_long_hood_roadster.glb` | Voiture (2 cases) | 0,488 × 0,355 × 1,177 | 12 000 / 785 Ko | `+Z` | `0°` | `(±0,18, 0,16, +0,57)` | `(±0,17, 0,17, -0,57)` |
| `car_04.glb` | Citadine rétro blanc/menthe pâle | `039_retro_electric_runabout.glb` | Voiture (2 cases) | 0,683 × 0,612 × 1,111 | 12 000 / 774 Ko | `+Z` | `0°` | `(±0,24, 0,24, +0,54)` | `(±0,24, 0,24, -0,54)` |
| `car_05.glb` | Break vintage noir | `046_vintage_hearse_wagon.glb` | Voiture (2 cases) | 0,456 × 0,408 × 1,146 | 12 000 / 871 Ko | `+Z` | `0°` | `(±0,17, 0,18, +0,56)` | `(±0,17, 0,20, -0,56)` |
| `car_06.glb` | Taxi jaune / orange | `006_two_tone_taxi_sedan.glb` | Voiture (2 cases) | 0,521 × 0,498 × 1,117 | 12 000 / 868 Ko | `+Z` | `0°` | `(±0,19, 0,20, +0,54)` | `(±0,19, 0,21, -0,54)` |
| `car_07.glb` | Microcar arrondie bleu clair | `004_compact_bubble_microcar.glb` | Voiture (2 cases) | 0,582 × 0,608 × 1,114 | 12 000 / 786 Ko | `+Z` | `0°` | `(±0,20, 0,24, +0,54)` | `(±0,20, 0,24, -0,54)` |
| `car_08.glb` | Coupé liftback vert olive | `037_sporty_liftback_coupe.glb` | Voiture (2 cases) | 0,546 × 0,419 × 1,148 | 12 000 / 820 Ko | `+Z` | `0°` | `(±0,20, 0,18, +0,56)` | `(±0,20, 0,21, -0,56)` |
| `car_09.glb` | Break aventurier turquoise | `044_raised_estate_adventure_car.glb` | Voiture (2 cases) | 0,488 × 0,485 × 1,154 | 11 999 / 885 Ko | `+Z` | `0°` | `(±0,18, 0,21, +0,56)` | `(±0,18, 0,23, -0,56)` |
| `car_10.glb` | Coupé luxe marron/bronze | `036_two_door_luxury_hardtop.glb` | Voiture (2 cases) | 0,469 × 0,348 × 1,137 | 12 000 / 810 Ko | `+Z` | `0°` | `(±0,17, 0,16, +0,55)` | `(±0,17, 0,17, -0,55)` |
| `truck_01.glb` | Camion-caisse bleu & blanc | `027_box_body_delivery_truck.glb` | Camion (3 cases) | 0,493 × 0,559 × 0,983 | 12 000 / 733 Ko | `+Z` | `0°` | `(±0,18, 0,18, +0,48)` | `(±0,19, 0,18, -0,48)` |
| `truck_02.glb` | Grand fourgon bleu foncé | `017_long_wheelbase_cargo_van.glb` | Camion (3 cases) | 0,521 × 0,486 × 1,115 | 12 000 / 766 Ko | `+Z` | `0°` | `(±0,19, 0,18, +0,54)` | `(±0,19, 0,20, -0,54)` |
| `truck_03.glb` | Camion-benne orange | `028_small_dump_truck.glb` | Camion (3 cases) | 0,526 × 0,575 × 1,116 | 12 000 / 830 Ko | `+Z` | `0°` | `(±0,19, 0,20, +0,54)` | `(±0,19, 0,20, -0,54)` |
| `truck_04.glb` | Minibus bleu & blanc | `047_airport_shuttle_minibus.glb` | Camion (3 cases) | 0,472 × 0,526 × 1,111 | 12 000 / 833 Ko | `+Z` | `0°` | `(±0,18, 0,19, +0,54)` | `(±0,18, 0,20, -0,54)` |

> **Mise à l'échelle dans `VehicleFactory`** : comme ces modèles bruts ont une longueur `Z ≈ 1,11–1,18` (et `0,98` pour `truck_01`), appliquer un facteur d'échelle adapté à `Constants.CELL_SIZE` :
> - Voiture (2 cases) : `scaleZ = (2 * CELL_SIZE * 0.88) / dimZ`
> - Camion (3 cases) : `scaleZ = (3 * CELL_SIZE * 0.90) / dimZ`

---

## 4. Décors Nature (`assets/Models/nature/`) & Ville (`assets/Models/town/`)

| Modèle | Dimensions (X × Y × Z) | Triangles | Poids | Remarque d'échelle |
|---|---|---:|---:|---|
| `nature/tree_oak_1.glb` | 8,94 × 9,72 × 8,30 | 42 103 | 938 Ko | Alpha CLIP sur feuillage ; limiter le nombre d'instances (42k tris) |
| `nature/tree_oak_2.glb` | 1,24 × 1,52 × 0,81 | 746 | 852 Ko | Jeune arbre ; scaler `×2,5` environ |
| `nature/tree_pine_1.glb` | 6,70 × 10,18 × 6,34 | 2 888 | 936 Ko | Sapin complet |
| `nature/bush_1.glb` | 2,50 × 1,11 × 2,14 | 880 | 118 Ko | Buisson rond |
| `nature/bush_2.glb` | 1,25 × 0,29 × 1,00 | 1 533 | 65 Ko | Fougère |
| `nature/bush_3.glb` | 0,76 × 0,30 × 0,75 | 1 696 | 61 Ko | Plante feuillue |
| `nature/flowers_1..3.glb` | ~0,36–0,43 × 0,26–0,54 | 762–1 214 | 29–47 Ko | Pâquerettes, tulipes, trèfles |
| `nature/rock_1..3.glb` | ~0,71–1,33 × 0,14–0,88 | 48–60 | 10–11 Ko | Rochers low poly |
| `nature/grass_tuft.glb` | 0,65 × 0,29 × 0,63 | 448 | 22 Ko | Touffe d'herbe |
| `nature/bench.glb` & `town/bench.glb` | 2,39 × 0,83 × 1,09 | 1 176 | 234 Ko | Banc sans dossier (échelle réelle ~mètres) |
| `town/house_1..6.glb` | 669–950 × 478–1108 × 297–657 | 108–756 | 55–117 Ko | Issu de `CityPackFree.blend` en cm → appliquer **`scale = 0.01f`** dans `TownTheme` |
| `town/wall_low.glb` | 233,75 × 121,59 × 57,74 | 96 | 67 Ko | Issu de `CityPackFree.blend` en cm → appliquer **`scale = 0.01f`** |
| `town/road_straight.glb` | 18,79 × 0,60 × 28,18 | 156 | 9 Ko | Route droite |
| `town/road_corner.glb` | 31,14 × 0,60 × 36,00 | 312 | 16 Ko | Virage |
| `town/road_crossing.glb` | 28,18 × 0,60 × 28,18 | 398 | 21 Ko | Carrefour 4 voies |
| `town/sidewalk.glb` | 22,73 × 0,88 × 22,73 | 184 | 12 Ko | Dalle trottoir |
| `town/traffic_light.glb` | 0,80 × 4,03 × 1,01 | 1 185 | 429 Ko | Feu piéton |
| `town/sign_1.glb` | 1,06 × 3,35 × 0,81 | 670 | 414 Ko | Panneau passage piéton |

---

## 5. Musique (`assets/Music/`) & Sons (`assets/Sounds/`)

### Musique

"Carefree" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Ascending the Vale" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Local Forecast - Elevator" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

| Fichier final | Titre | Artiste | Licence | Lien | Utilisation |
|---|---|---|---|---|---|
| `assets/Music/menu.ogg` | Carefree | Kevin MacLeod | CC-BY 4.0 | http://creativecommons.org/licenses/by/4.0/ | Menu principal (205 s, 2,79 Mo) |
| `assets/Music/garden.ogg` | Ascending the Vale | Kevin MacLeod | CC-BY 4.0 | http://creativecommons.org/licenses/by/4.0/ | Monde Jardin, niveaux 1–10 (248 s, 2,55 Mo) |
| `assets/Music/town.ogg` | Local Forecast - Elevator | Kevin MacLeod | CC-BY 4.0 | http://creativecommons.org/licenses/by/4.0/ | Monde Ville, niveaux 11–20 (189 s, 2,65 Mo) |
| `assets/Music/amb_birds.ogg` | Ambiance oiseaux | Non précisé (`_raw_assets/sons/`) | À confirmer | — | Boucle 30 s — Jardin (0,34 Mo) |
| `assets/Music/amb_city.ogg` | Ambiance ville | Non précisé (`_raw_assets/sons/`) | À confirmer | — | Boucle 30 s — Ville (0,44 Mo) |

### Effets sonores (`assets/Sounds/`, WAV mono 44,1 kHz, normalisés -3 dB)
- `click.wav` (0,04 s) — clic UI
- `engine_start.wav` (2,46 s) — démarrage moteur à la sélection
- `engine_loop.wav` (4,00 s) — boucle moteur sans clic
- `engine_accel.wav` (2,40 s) — accélération (extrait découpé)
- `star.wav` (1,37 s) — apparition étoile résultat
- `win.wav` (1,25 s) — **placeholder** synthétique (`tools/generate_placeholders.py`)
- `bump.wav` (0,35 s) — **placeholder** synthétique (`tools/generate_placeholders.py`)
- `brake.wav` (0,55 s) — **placeholder** synthétique (`tools/generate_placeholders.py`)
- `horn.wav` (0,45 s) — **placeholder** synthétique (`tools/generate_placeholders.py`)

---

## 6. Ajouter un nouvel asset

Voir la procédure complète dans [tools/add_new_assets.md](../tools/add_new_assets.md), puis exécuter :
```bash
python tools/check_assets.py
```
