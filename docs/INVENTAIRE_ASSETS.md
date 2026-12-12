# Inventaire complet des assets bruts — Gridlock 3D

> **Statut** : Inventaire réalisé avant copie/conversion dans `assets/`. En attente de votre validation sur la sélection proposée (véhicules, décors, textures, audio, convention de nommage des voitures).

---

## 1. Vue d'ensemble des packs et fichiers bruts

| Pack / Dossier source | Formats disponibles | Nb de modèles / fichiers | Licence / README détecté | Statut / Utilité |
|---|---|---:|---|---|
| `retro-vehicles-50-cars-vans-utility-truck-3d-models-glb.zip` | GLB (avec textures 4K intégrées) | 50 modèles | **Aucun** (`LICENSE`/`README` absent) — *spajx123c, itch.io, générés par IA, licence non précisée* | **Véhicules** (voitures + camions + cible rouge). **Tous ~50 000 triangles** → décimation (< 20 000 tris) + compression textures requises. Voir [VEHICULES.md](file:///d:/Users/LEGION/gridlock3d/docs/VEHICULES.md). |
| `CityPackFree.rar` | BLEND, FBX | 1 scène contenant **28 maillages** (~13 bâtiments, ~15 props) | **Aucun** dans l'archive (à vérifier sur la page source) | **Ville (`town/`)** : 13 maisons/immeubles variés (`house_1..6`+), barrières/murets, cônes, poubelles. Nécessite Blender pour séparer et exporter en GLB. |
| `road pack.zip` | GLB, FBX, OBJ (+ MTL) | 6 modèles | **Aucun** dans l'archive | **Ville (`town/`)** : `straightRoad`, `curvedRoad`, `intersectionRoad`, `block1..3` (trottoirs/blocs). Déjà en GLB très léger (156–408 tris). |
| `StreetPropsVol01–Starter Pack (Free).rar` | GLB, FBX, OBJ (+ MTL), PNG | 6 modèles | `LICENSE.txt` : **CloudyCreates** (usage perso/éducatif/commercial OK, pas de revente/IA/redistribution brute) | **Ville & Jardin** : banc sans dossier (`bench`), feu piéton (`traffic_light`), panneau passage piéton (`sign_1`), potelet, poubelle, cône. Déjà en GLB (316–1426 tris). |
| `Stylized_Nature_Pack_Free.zip` | FBX (+ textures PNG) | 19 modèles individuels (+ 1 fichier groupé + `Setup_Nature.lua`) | `README.txt` : **Licence perso/commerciale gratuite** (pas de revente/redistribution des fichiers bruts ; crédit apprécié) | **Jardin (`nature/`)** : `Tree_Medium_A`, `Tree_Pine_B`, `Sapling_A`, `Bush_Plain_A`, `Flower_Daisy_A`, `Flower_Tulip_Red`, `Grass_Tuft_A`, `Grass_Patch_A`, `Fern_A`, `Rock_Boulder_A`, `Rock_Flat_A`, `Rock_Medium_A`, etc. Nécessite Blender pour conversion FBX → GLB (+ alpha feuilles). |
| `PavingStones029_4K-PNG.zip` | PNG 4K (Color, NormalGL, NormalDX, Roughness, AO, Displacement) | 1 matériau PBR | ambientCG (CC0 sur le site, pas de fichier licence dans le zip) | **Textures (`ground/`)** : pavés (`paving_albedo/normal/rough/ao`), à redimensionner de 4K → 2K max et convertir en JPG. |
| `PavingStones036_4K-PNG.zip` | PNG 4K (Color, NormalGL, NormalDX, Roughness, AO, Displacement) | 1 matériau PBR | ambientCG (CC0 sur le site, pas de fichier licence dans le zip) | **Textures (`ground/`)** : 2e variante de pavés (utile comme variante ou pour `sidewalk`/`courtyard`). |
| `kloofendal_48d_partly_cloudy_puresky_4k.exr` | EXR 4K (`4096×2048`) | 1 HDRI | Poly Haven (CC0) | **Ciel (`sky/`)** : ciel diurne partiellement nuageux → à convertir/redimensionner en `garden_day.hdr` (2K `2048×1024`). |
| `_raw_assets/sons/` | WAV | 7 fichiers | Non inclus dans les fichiers | **Sons (`Sounds/` & `Music/`)** : 5 effets (`click`, `engine_start`, `engine_loop`, `engine_accel`, `star`) + 2 ambiances (`amb_birds`, `amb_city`). |
| `_raw_assets/music/` | MP3 | 3 morceaux | **CC-BY 4.0** (Kevin MacLeod — `incompetech.com`) | **Musique (`Music/`)** : `Carefree` (`menu.ogg`), `Ascending the Vale` (`garden.ogg`), `Local Forecast - Elevator` (`town.ogg`). |

---

## 2. Détail des packs 3D et sélection proposée

### A. Véhicules (`assets/Models/cars/`)
Voir l'analyse complète des 50 modèles dans [VEHICULES.md](file:///d:/Users/LEGION/gridlock3d/docs/VEHICULES.md).
- **Voiture cible (`car_red.glb`)** : `032_fastback_grand_tourer.glb` (Coupé GT rouge vif d'origine, silhouette très reconnaissable).
- **10 Voitures (2 cases, aucune couleur rouge)** :
  - `car_01.glb` ← `005_square_executive_sedan.glb` (bleu marine)
  - `car_02.glb` ← `003_wedge_sport_coupe.glb` (jaune vif)
  - `car_03.glb` ← `031_long_hood_roadster.glb` (vert foncé)
  - `car_04.glb` ← `039_retro_electric_runabout.glb` (blanc/argent)
  - `car_05.glb` ← `046_vintage_hearse_wagon.glb` (noir)
  - `car_06.glb` ← `006_two_tone_taxi_sedan.glb` (jaune/orange taxi)
  - `car_07.glb` ← `004_compact_bubble_microcar.glb` (bleu clair)
  - `car_08.glb` ← `037_sporty_liftback_coupe.glb` (vert olive)
  - `car_09.glb` ← `044_raised_estate_adventure_car.glb` (turquoise)
  - `car_10.glb` ← `036_two_door_luxury_hardtop.glb` (marron/bronze)
- **4 Camions / Grands véhicules (3 cases, aucune couleur rouge)** :
  - `truck_01.glb` ← `027_box_body_delivery_truck.glb` (camion-caisse bleu & blanc)
  - `truck_02.glb` ← `017_long_wheelbase_cargo_van.glb` (grand fourgon bleu foncé)
  - `truck_03.glb` ← `028_small_dump_truck.glb` (camion-benne orange chantier)
  - `truck_04.glb` ← `047_airport_shuttle_minibus.glb` (minibus bleu & blanc)
- **Question de nommage à valider** : la liste cible §3 mentionne `car_blue`, `car_green`, `car_yellow`, `car_white`, `car_black`, `car_taxi`, `car_police`, `van`, `truck_box`, `truck_delivery`, `truck_garbage`, tandis que la consigne véhicules mentionne `car_01..10.glb` et `truck_01..04.glb`. **Je propose** de suivre `car_red.glb`, `car_01.glb`…`car_10.glb`, `truck_01.glb`…`truck_04.glb` (et si besoin de fournir aussi `car_blue/green/yellow/white/black/taxi` + `truck_box/delivery` ou de garder une seule convention propre pour éviter les doublons — merci de confirmer votre préférence !). Note : `car_police.glb`, `truck_garbage.glb`, `wheel.glb` sont absents du pack (roues intégrées aux carrosseries).

### B. Nature (`assets/Models/nature/`)
Source principale : `Stylized_Nature_Pack_Free` (19 FBX individuels, 48 à 2 888 triangles chacun — très légers).
**Sélection proposée (conversion FBX → GLB via Blender)** :
- `tree_oak_1.glb` ← `Tree_Medium_A.fbx` (1 399 tris — feuillu principal)
- `tree_oak_2.glb` ← `Sapling_A.fbx` (746 tris — jeune feuillu)
- `tree_pine_1.glb` ← `Tree_Pine_B.fbx` (2 888 tris — sapin)
- `bush_1.glb` ← `Bush_Plain_A.fbx` (880 tris)
- `bush_2.glb` ← `Fern_A.fbx` (1 533 tris — fougère/buisson bas)
- `bush_3.glb` ← `Plant_Leafy_A.fbx` (1 696 tris — plante feuillue)
- `flowers_1.glb` ← `Flower_Daisy_A.fbx` (867 tris)
- `flowers_2.glb` ← `Flower_Tulip_Red.fbx` (762 tris)
- `flowers_3.glb` ← `Clover_Patch_A.fbx` (1 214 tris — trèfles)
- `rock_1.glb` ← `Rock_Boulder_A.fbx` (60 tris)
- `rock_2.glb` ← `Rock_Medium_A.fbx` (58 tris)
- `rock_3.glb` ← `Rock_Flat_A.fbx` (48 tris)
- `grass_tuft.glb` ← `Grass_Tuft_A.fbx` (448 tris)
- `bench.glb` ← `Furniture_StreetBench_02_Backless.glb` (de `StreetPropsVol01`, 1 176 tris)
- *(Bonus utiles non demandés explicitement mais disponibles : `Log_A`, `Stump_A`, `Mushroom_Red_A`, `Grass_Patch_A`)*
- **Manquants dans Nature** : `tree_oak_3`, `tree_pine_2`, `tree_birch_1..2`, `fence.glb`, `fence_corner.glb`, `fence_gate.glb`, `path_stone.glb` (Note : `Rock_Flat_A` peut servir temporairement ou être complété par un pack Kenney Nature Kit CC0).

### C. Ville (`assets/Models/town/`)
Sources : `CityPackFree` (.blend / .fbx), `road pack` (.glb), `StreetPropsVol01` (.glb).
**Sélection proposée** :
- Depuis `road pack` (GLB directs, 156–408 tris) :
  - `road_straight.glb` ← `straightRoad.glb`
  - `road_corner.glb` ← `curvedRoad.glb`
  - `road_crossing.glb` ← `intersectionRoad.glb`
  - `sidewalk.glb` ← `block2.glb` (dalle trottoir carrée 22,7×22,7, 184 tris ; `block1.glb` / `block3.glb` en variantes si utile)
- Depuis `StreetPropsVol01` (GLB directs, 316–1 426 tris) :
  - `bench.glb` ← `Furniture_StreetBench_02_Backless.glb`
  - `traffic_light.glb` ← `Prop_PedestrianTrafficLight.glb`
  - `sign_1.glb` ← `Sign_PedestrianCrossing_01.glb`
  - *(Bonus : `Prop_MetalBollard.glb`, `Prop_SidewalkTrashBin.glb`, `Prop_TrafficCone.glb`)*
- Depuis `CityPackFree.blend` / `.fbx` (export individuel via Blender, 96–756 tris chacun) :
  - `house_1.glb` à `house_6.glb` ← 6 bâtiments distincts parmi les 13 disponibles (`Cube.001`, `Cube.002`, `Cube.005`, `Cube.006`, `Cube.012`, `Cube.021` — variété maisons à toit en pente + immeubles + boutique à auvent).
  - `wall_low.glb` ← `Cube.038_Material.049_0` (longue bordure/muret) ou `Cube.033_Material.047_0` (barrière) après vérification visuelle dans Blender.
  - `lamp.glb` / `sign_2..3` / `crosswalk` : à vérifier dans `CityPackFree.blend` (certains petits props non nommés comme `Cube.035`, `Cube.039..041` peuvent être des lampadaires/panneaux/passages ; sinon listés dans `ASSETS_MANQUANTS.md`).
- **Manquants probables dans Town** : `road_end.glb`, `lamp.glb` (si absent de `CityPackFree.blend`), `sign_2.glb`, `sign_3.glb`, `crosswalk.glb`.

### D. Textures sol & ciel (`assets/Textures/`)
- **`Textures/ground/`** :
  - `paving_albedo.jpg`, `paving_normal.jpg` (depuis `NormalGL`), `paving_rough.jpg`, `paving_ao.jpg` ← issus de `PavingStones029_4K-PNG` (redimensionnés en `2048×2048` JPG). *(Et `PavingStones036` gardé en réserve ou variante si souhaité.)*
  - **Manquants dans `ground/`** : `grass_*`, `asphalt_*`, `dirt_path_*`, `gravel_*` (aucun fichier source dans `_raw_assets/`).
- **`Textures/sky/`** :
  - `garden_day.hdr` ← `kloofendal_48d_partly_cloudy_puresky_4k.exr` converti en `.hdr` Radiance 2K (`2048×1024`).
  - **Manquants dans `sky/`** : `town_afternoon.hdr` (et optionnel `town_sunset.hdr`).

---

## 3. Inventaire & analyse Audio

### A. Sons bruts (`_raw_assets/sons/`)
| Fichier source | Format & Specs | Durée | Niveau Peak / RMS | Silences (début / fin) | Rôle proposé & Destination |
|---|---|---:|---|---|---|
| `amb_birds.wav` | WAV 2ch 48 kHz 24-bit | 126,30 s | -25,4 dB / -53,7 dB | 33 ms / 1 231 ms | **Ambiance Jardin** → `assets/Music/amb_birds.ogg` (stéréo, normalisé ~-14 dB, coupé & bouclé avec fondu croisé) |
| `amb_city.wav` | WAV 2ch 48 kHz 24-bit | 239,21 s | -34,7 dB / -56,9 dB | 3 ms / 44 ms | **Ambiance Ville** → `assets/Music/amb_city.ogg` (stéréo, normalisé ~-14 dB, bouclé avec fondu croisé) |
| `click.wav` | WAV 2ch 96 kHz 16-bit | 0,05 s | -17,0 dB / -39,1 dB | 7 ms / 23 ms | **Clic UI (`click`)** → `assets/Sounds/click.wav` (mono 44,1 kHz, normalisé -3 dB, silences coupés) |
| `engine_accel.wav` | WAV 1ch 48 kHz 24-bit | 41,55 s | -0,7 dB / -17,3 dB | 155 ms / 443 ms | **Accélération (`engine_accel`)** → `assets/Sounds/engine_accel.wav` (**trop long : 41,5 s** ; extraire le meilleur passage de ~1,5–2,5 s, mono 44,1 kHz, -3 dB) |
| `engine_loop.wav` | WAV 2ch 44,1 kHz 16-bit | 15,14 s | -27,2 dB / -37,9 dB | 2 ms / 0 ms | **Boucle moteur (`engine_loop`)** → `assets/Sounds/engine_loop.wav` (mono 44,1 kHz, normalisé -3 dB, boucle propre avec fondu croisé) |
| `engine_start.wav` | WAV 2ch 48 kHz 24-bit | 2,52 s | -1,4 dB / -16,8 dB | 21 ms / 12 ms | **Démarrage moteur (`engine_start`)** → `assets/Sounds/engine_start.wav` (mono 44,1 kHz, normalisé -3 dB, silences coupés) |
| `star.wav` | WAV 2ch 44,1 kHz 16-bit | 2,05 s | -4,3 dB / -25,6 dB | 15 ms / 647 ms | **Étoile (`star`)** → `assets/Sounds/star.wav` (mono 44,1 kHz, normalisé -3 dB, silence de fin coupé → ~1,4 s) |

**Sons manquants dans `_raw_assets/sons/`** : `bump.wav` (choc), `horn.wav` (klaxon), `win.wav` (victoire — *ou synthétisable via `generate_placeholders.py` en fanfare/accord simple si vous le souhaitez*), `brake.wav` (freinage).

### B. Musiques brutes (`_raw_assets/music/`)
| Fichier source | Format & Specs | Durée | Artiste & Licence | Rôle & Destination |
|---|---|---:|---|---|
| `Carefree.mp3` | MP3 44,1 kHz Stéréo (6,26 Mo) | 3:25 (205,1 s) | Kevin MacLeod (`incompetech.com`) — **CC-BY 4.0** | `assets/Music/menu.ogg` (OGG Vorbis stéréo ~q4, ≤ 3 Mo, normalisé ~-12 dB, fade in/out 2 s) |
| `Ascending the Vale.mp3` | MP3 44,1 kHz Stéréo (7,56 Mo) | 4:07 (247,6 s) | Kevin MacLeod (`incompetech.com`) — **CC-BY 4.0** | `assets/Music/garden.ogg` (OGG Vorbis stéréo ~q4, ≤ 3 Mo, normalisé ~-12 dB, fade in/out 2 s) |
| `Local Forecast - Elevator.mp3` | MP3 44,1 kHz Stéréo (7,22 Mo) | 3:09 (189,2 s) | Kevin MacLeod (`incompetech.com`) — **CC-BY 4.0** | `assets/Music/town.ogg` (OGG Vorbis stéréo ~q4, ≤ 3 Mo, normalisé ~-12 dB, fade in/out 2 s) |

---

## 4. Points à valider avant traitement & copie vers `assets/`

1. **Sélection des véhicules** : Confirmez-vous `032_fastback_grand_tourer.glb` comme `car_red.glb` (TargetCar), les 10 voitures (`car_01`..`car_10`) et les 4 camions (`truck_01`..`truck_04`) ?
2. **Convention de nommage des véhicules** : Préférez-vous `car_01..car_10.glb` + `truck_01..truck_04.glb`, ou les noms de la liste §3 (`car_blue.glb`, `car_green.glb`, `car_yellow.glb`, `car_white.glb`, `car_black.glb`, `car_taxi.glb`, `truck_box.glb`, `truck_delivery.glb`, etc.) ?
3. **Décimation des 50 véhicules** : Tous les GLB bruts font ~50 000 triangles et ~35 Mo (textures 4K). Confirmez-vous la décimation à `< 15 000` triangles et la réduction des textures à `1024×1024` pour respecter `< 20 000` tris ?
4. **Sélections Nature / Town / Textures / Audio** : Validez-vous les correspondances proposées ci-dessus (ainsi que la génération des icônes PNG, étoiles, logo et éventuels sons simples dans `tools/generate_placeholders.py`) ?
5. **Outils système manquants** : `blender`, `ffmpeg` et `ffprobe` ne sont pas encore installés sur cette machine. Autorisez-vous leur installation via `winget` (`BlenderFoundation.Blender.LTS.4.5` et `Gyan.FFmpeg`) pour exécuter les conversions ?
