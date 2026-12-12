# Inventaire détaillé des véhicules (Retro Vehicles — 50 modèles)
- **Pack** : *Retro Vehicles: 50 Cars, Vans and Utility Truck 3D Models* par `spajx123c` (itch.io)
- **Licence / README dans l'archive** : **Aucun fichier `LICENSE` ni `README` trouvé** dans l'archive `.zip`. Mention imposée : *licence non précisée, usage pédagogique, modèles générés par IA*.
- **Point critique qualité / poids** :
  - **Tous les 50 modèles** ont ~**50 000 triangles** (49 936 à 50 112) et pèsent **31,7 à 42,2 Mo** chacun (textures PBR 4K `4096×4096` intégrées).
  - Ils dépassent donc tous le plafond de **20 000 triangles** à l'état brut : lors de l'étape de traitement (après votre validation), ils devront être **décimés** via Blender (`< 12 000–15 000` triangles) et leurs textures redimensionnées (`≤ 1024×1024` JPEG/PNG) pour descendre autour de ~1–2 Mo par GLB.
  - **Normalisation d'échelle d'origine** : tous les modèles sont normalisés autour d'une longueur `Z ≈ 1.0–1.18` unité dans le pack brut. L'échelle finale en jeu (2 cases pour les voitures, 3 cases pour les camions) sera donc ajustée dans `VehicleFactory` / `Constants` ou normalisée à l'export.
  - **Anomalies géométriques repérées** : `013_flat_front_minibus` (incliné à ~45°), `048_wheelchair_access_microvan` (rampe ouverte dépassant latéralement, `X=0.71`), `050_station_wagon_camper` (auvent/toit déployé irrégulier), `016_ice_cream_service_van` (cône géant asymétrique), `040_small_open_top_buggy` et `049_snow_service_utility_truck` (lame avant).

## 1. Tableau complet des 50 véhicules

| Nom d'origine | Dimensions (L×l×H = Z×X×Y) | Ratio L/l | Hauteur rel. (H/L) | Triangles | Taille brute | Axe avant | Couleur dominante | Catégorie proposée |
|---|---|---:|---:|---:|---:|---|---|---|
| `001_boxy_city_hatchback.glb` | 0.52 × 0.58 × 1.11 | 1.12 | 1.92 | 50,004 | 38.3 Mo | `-Z` | Rouge vif | CIBLE (candidat) — citadine cubique rouge |
| `002_long_roof_family_wagon.glb` | 0.37 × 0.46 × 1.15 | 1.25 | 2.50 | 50,000 | 41.4 Mo | `-Z` | Vert olive foncé | VOITURE (2 cases) — break familial |
| `003_wedge_sport_coupe.glb` | 0.34 × 0.55 × 1.12 | 1.61 | 2.05 | 50,004 | 32.9 Mo | `-Z` | Jaune vif | VOITURE (2 cases) — coupé sport |
| `004_compact_bubble_microcar.glb` | 0.61 × 0.58 × 1.11 | 1.04 | 1.83 | 49,992 | 40.2 Mo | `-Z` | Bleu clair / pastel | VOITURE (2 cases) — micro-citadine |
| `005_square_executive_sedan.glb` | 0.38 × 0.49 × 1.15 | 1.29 | 2.32 | 50,000 | 38.4 Mo | `-Z` | Bleu marine foncé | VOITURE (2 cases) — berline carrée |
| `006_two_tone_taxi_sedan.glb` | 0.50 × 0.52 × 1.12 | 1.05 | 2.14 | 50,000 | 39.6 Mo | `-Z` | Jaune / orange taxi | VOITURE (2 cases) — taxi |
| `007_canvas_roof_beach_car.glb` | 0.61 × 0.54 × 1.11 | 1.12 | 1.82 | 50,000 | 34.6 Mo | `-Z` | Beige / blanc cassé | VOITURE (2 cases) — voiture de plage |
| `008_rear_engine_economy_car.glb` | 0.55 × 0.53 × 1.14 | 1.03 | 2.07 | 50,004 | 36.0 Mo | `-Z` | Rouge | CIBLE (candidat) — citadine rétro rouge |
| `009_raised_rally_hatchback.glb` | 0.57 × 0.63 × 1.11 | 1.11 | 1.76 | 50,000 | 40.4 Mo | `-Z` | Blanc (bandes rouges/noires) | VOITURE (à éviter : accents rouges) |
| `010_compact_three_door_van.glb` | 0.57 × 0.59 × 1.10 | 1.03 | 1.87 | 50,006 | 35.1 Mo | `-Z` | Bleu moyen | VOITURE (2 cases) — monospace compact |
| `011_rounded_delivery_van.glb` | 0.58 × 0.62 × 1.09 | 1.06 | 1.76 | 50,000 | 37.9 Mo | `+Z` | Bleu clair | CAMION / FOURGON (3 cases) — fourgon arrondi |
| `012_high_roof_camper_van.glb` | 0.70 × 0.57 × 1.03 | 1.23 | 1.48 | 49,984 | 39.6 Mo | `-Z` | Beige / vert olive | CAMION / FOURGON (3 cases) — camping-car |
| `013_flat_front_minibus.glb` | 0.55 × 1.02 × 1.09 | 1.84 | 1.07 | 49,984 | 34.5 Mo | `incliné (~45°)` | Orange / brun | EXCLUS — modèle incliné/mal orienté |
| `014_compact_panel_van.glb` | 0.56 × 0.64 × 1.07 | 1.13 | 1.69 | 49,976 | 35.7 Mo | `-Z` | Jaune / crème | CAMION / FOURGON (3 cases) — fourgon tôlé |
| `015_windowed_passenger_van.glb` | 0.53 × 0.60 × 1.08 | 1.12 | 1.80 | 50,012 | 37.8 Mo | `-Z` | Marron / beige | CAMION / FOURGON (3 cases) — minibus vitré |
| `016_ice_cream_service_van.glb` | 0.77 × 0.54 × 0.96 | 1.44 | 1.24 | 49,960 | 42.2 Mo | `-Z` | Rose / blanc (cône) | EXCLUS — trop atypique (cornet géant) |
| `017_long_wheelbase_cargo_van.glb` | 0.48 × 0.52 × 1.11 | 1.07 | 2.15 | 50,084 | 34.6 Mo | `-Z` | Bleu foncé | CAMION / FOURGON (3 cases) — grand utilitaire |
| `018_four_wheel_drive_expedition_van.glb` | 0.75 × 0.62 × 1.07 | 1.21 | 1.43 | 50,000 | 31.7 Mo | `-Z` | Vert kaki / noir | CAMION / FOURGON (3 cases) — van expédition |
| `019_vintage_ambulance_van.glb` | 0.62 × 0.60 × 1.05 | 1.04 | 1.68 | 50,000 | 38.7 Mo | `-Z` | Blanc & rouge | EXCLUS (accents rouges) — ambulance |
| `020_step_side_parcel_van.glb` | 0.59 × 0.58 × 1.02 | 1.02 | 1.72 | 50,000 | 37.9 Mo | `-Z` | Turquoise / cyan | CAMION / FOURGON (3 cases) — fourgon colis |
| `021_short_bed_pickup.glb` | 0.44 × 0.55 × 1.13 | 1.24 | 2.05 | 49,954 | 35.5 Mo | `-Z` | Bleu | VOITURE / PICKUP (2 cases) |
| `022_wood_sided_farm_pickup.glb` | 0.44 × 0.55 × 1.10 | 1.26 | 1.99 | 49,992 | 37.2 Mo | `-Z` | Beige / bois marron | CAMION / PICKUP (3 cases) — utilitaire ridelles |
| `023_crew_cab_utility_truck.glb` | 0.44 × 0.50 × 1.12 | 1.12 | 2.25 | 50,008 | 33.6 Mo | `-Z` | Vert forêt foncé | CAMION / PICKUP (3 cases) — pickup double cabine |
| `024_compact_tow_truck.glb` | 0.51 × 0.46 × 1.13 | 1.10 | 2.23 | 50,000 | 36.2 Mo | `-Z` | Jaune | CAMION (3 cases) — dépanneuse |
| `025_flatbed_market_truck.glb` | 0.44 × 0.46 × 1.09 | 1.04 | 2.37 | 50,004 | 35.8 Mo | `-Z` | Cabine rouge / plateau bois | EXCLUS (cabine rouge) |
| `026_canvas_covered_military_utility.glb` | 0.59 × 0.53 × 1.02 | 1.11 | 1.73 | 50,098 | 35.8 Mo | `-Z` | Vert olive / kaki | CAMION (3 cases) — camion bâché |
| `027_box_body_delivery_truck.glb` | 0.56 × 0.49 × 0.98 | 1.13 | 1.76 | 50,000 | 33.7 Mo | `-Z` | Cabine bleue / caisse blanche | CAMION (3 cases) — camion-caisse de livraison |
| `028_small_dump_truck.glb` | 0.58 × 0.53 × 1.12 | 1.09 | 1.94 | 50,008 | 36.1 Mo | `-Z` | Orange chantier | CAMION (3 cases) — camion-benne |
| `029_fire_service_pickup.glb` | 0.45 × 0.53 × 1.10 | 1.17 | 2.08 | 50,010 | 38.6 Mo | `-Z` | Rouge pompier | EXCLUS (rouge, non-cible) |
| `030_cab_over_maintenance_truck.glb` | 0.62 × 0.53 × 0.98 | 1.17 | 1.59 | 50,020 | 35.0 Mo | `-Z` | Blanc / gris (bras orange) | CAMION (3 cases) — camion nacelle |
| `031_long_hood_roadster.glb` | 0.35 × 0.49 × 1.18 | 1.37 | 2.42 | 50,000 | 34.5 Mo | `-Z` | Vert foncé | VOITURE (2 cases) — roadster long capot |
| `032_fastback_grand_tourer.glb` | 0.36 × 0.49 × 1.15 | 1.37 | 2.34 | 50,000 | 35.2 Mo | `-Z` | Rouge vif | CIBLE RECOMMANDÉE — coupé GT rouge |
| `033_angular_targa_coupe.glb` | 0.36 × 0.53 × 1.15 | 1.47 | 2.15 | 50,000 | 33.2 Mo | `-Z` | Jaune doré | VOITURE (2 cases) — coupé targa |
| `034_compact_convertible.glb` | 0.43 × 0.51 × 1.16 | 1.21 | 2.26 | 50,004 | 35.0 Mo | `-Z` | Bleu ciel | VOITURE (2 cases) — cabriolet |
| `035_wide_fender_rally_coupe.glb` | 0.43 × 0.59 × 1.15 | 1.37 | 1.95 | 50,000 | 39.3 Mo | `-Z` | Bleu / blanc (décalques) | VOITURE (2 cases) — coupé rallye |
| `036_two_door_luxury_hardtop.glb` | 0.35 × 0.47 × 1.13 | 1.36 | 2.42 | 50,000 | 38.3 Mo | `-Z` | Marron / bronze | VOITURE (2 cases) — coupé luxe |
| `037_sporty_liftback_coupe.glb` | 0.42 × 0.55 × 1.15 | 1.31 | 2.10 | 50,112 | 35.2 Mo | `-Z` | Vert olive | VOITURE (2 cases) — coupé liftback |
| `038_streamlined_three_wheeler.glb` | 0.57 × 0.65 × 1.15 | 1.13 | 1.77 | 50,000 | 33.0 Mo | `-Z` | Rouge | EXCLUS (rouge + 3 roues atypique) |
| `039_retro_electric_runabout.glb` | 0.61 × 0.68 × 1.11 | 1.12 | 1.63 | 49,936 | 36.5 Mo | `-Z` | Blanc / argent | VOITURE (2 cases) — citadine blanche |
| `040_small_open_top_buggy.glb` | 0.54 × 0.66 × 1.10 | 1.20 | 1.67 | 50,016 | 36.8 Mo | `-Z` | Orange / noir | EXCLUS — buggy ouvert |
| `041_boxy_off_road_wagon.glb` | 0.49 × 0.53 × 1.12 | 1.09 | 2.10 | 49,978 | 38.4 Mo | `-Z` | Vert sauge / gris | VOITURE (2 cases) — 4×4 carré |
| `042_safari_roof_utility_vehicle.glb` | 0.62 × 0.54 × 1.07 | 1.14 | 1.74 | 49,992 | 39.3 Mo | `-Z` | Beige / sable | VOITURE (2 cases) — tout-terrain |
| `043_compact_service_jeep.glb` | 0.56 × 0.56 × 1.11 | 1.00 | 1.99 | 50,034 | 37.7 Mo | `-Z` | Rouge | EXCLUS (rouge, non-cible) |
| `044_raised_estate_adventure_car.glb` | 0.48 × 0.49 × 1.15 | 1.02 | 2.36 | 49,996 | 39.7 Mo | `-Z` | Turquoise / bleu-vert | VOITURE (2 cases) — break surélevé |
| `045_rural_postal_utility_car.glb` | 0.56 × 0.50 × 1.08 | 1.14 | 1.90 | 50,000 | 36.7 Mo | `-Z` | Jaune | VOITURE (2 cases) — break postal |
| `046_vintage_hearse_wagon.glb` | 0.41 × 0.45 × 1.14 | 1.12 | 2.52 | 49,970 | 39.2 Mo | `-Z` | Noir / gris très foncé | VOITURE (2 cases) — break noir |
| `047_airport_shuttle_minibus.glb` | 0.52 × 0.47 × 1.11 | 1.11 | 2.12 | 50,004 | 37.1 Mo | `+Z` | Bleu & blanc | CAMION / BUS (3 cases) — minibus |
| `048_wheelchair_access_microvan.glb` | 0.53 × 0.71 × 1.03 | 1.35 | 1.45 | 49,940 | 33.4 Mo | `-Z (rampe latérale)` | Gris / blanc | EXCLUS — rampe ouverte sur le côté |
| `049_snow_service_utility_truck.glb` | 0.50 × 0.42 × 1.03 | 1.19 | 2.05 | 50,000 | 34.1 Mo | `-Z` | Orange (lame chasse-neige) | EXCLUS — lame chasse-neige encombrante |
| `050_station_wagon_camper.glb` | 0.66 × 0.53 × 1.05 | 1.25 | 1.59 | 50,024 | 38.7 Mo | `-Z` | Beige / brun | EXCLUS — toit/auvent déployé cassé |

## 2. Sélection proposée (en attente de validation)

### Voiture cible (`car_red.glb`)
- **Recommandation n°1** : `032_fastback_grand_tourer.glb` → `assets/Models/cars/car_red.glb` — Coupé GT rouge vif d'origine, silhouette basse (`H=0.36`, `L/l=2.34`) très reconnaissable entre tous les autres véhicules.
- *Alternatives rouges existantes* : `001_boxy_city_hatchback.glb` (citadine rouge) ou `008_rear_engine_economy_car.glb` (rétro rouge).

### Voitures proposées (9 véhicules — 2 cases, aucune couleur rouge)
| Nom final proposé (`car_01..09` / cible §3) | Source d'origine | Couleur | Silhouette | Axe avant (correction) |
|---|---|---|---|---|
| `car_01.glb` (`car_blue.glb`) | `005_square_executive_sedan.glb` | Bleu marine | Berline carrée classique | `-Z` (rotation Y 180° si +Z requis) |
| `car_02.glb` (`car_yellow.glb`) | `003_wedge_sport_coupe.glb` | Jaune vif | Coupé sport anguleux | `-Z` |
| `car_03.glb` (`car_green.glb`) | `031_long_hood_roadster.glb` | Vert foncé | Roadster long capot | `-Z` |
| `car_04.glb` (`car_white.glb`) | `039_retro_electric_runabout.glb` | Blanc / argent | Citadine rétro compacte | `-Z` |
| `car_05.glb` (`car_black.glb`) | `046_vintage_hearse_wagon.glb` | Noir | Long break vintage | `-Z` |
| `car_06.glb` (`car_taxi.glb`) | `006_two_tone_taxi_sedan.glb` | Jaune / orange | Taxi avec panneau toit | `-Z` |
| `car_07.glb` | `004_compact_bubble_microcar.glb` | Bleu clair | Microcar arrondie | `-Z` |
| `car_08.glb` | `037_sporty_liftback_coupe.glb` | Vert olive | Coupé liftback | `-Z` |
| `car_09.glb` | `044_raised_estate_adventure_car.glb` | Turquoise / cyan | Break aventurier | `-Z` |
| `car_10.glb` | `036_two_door_luxury_hardtop.glb` | Marron / bronze | Coupé luxe 2 portes | `-Z` |

### Camions / Grands véhicules proposés (4 véhicules — 3 cases, aucune couleur rouge)
| Nom final proposé (`truck_01..04` / cible §3) | Source d'origine | Couleur | Silhouette | Axe avant |
|---|---|---|---|---|
| `truck_01.glb` (`truck_box.glb`) | `027_box_body_delivery_truck.glb` | Bleu & blanc | Camion-caisse carré | `-Z` |
| `truck_02.glb` (`truck_delivery.glb`) | `017_long_wheelbase_cargo_van.glb` | Bleu foncé | Grand fourgon long | `-Z` |
| `truck_03.glb` | `028_small_dump_truck.glb` | Orange chantier | Camion-benne | `-Z` |
| `truck_04.glb` | `047_airport_shuttle_minibus.glb` | Bleu & blanc | Minibus long vitré | `+Z` (déjà +Z) |

> **Note sur les modèles non retenus** : après validation, les modèles exclus / non utilisés pourront être déplacés vers `_raw_assets/vehicules_non_utilises/` (sans supprimer les archives `.zip` d'origine).
