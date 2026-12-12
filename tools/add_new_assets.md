# Procédure d'ajout incrémental de nouveaux assets (`tools/add_new_assets.md`)

Lorsque vous ajoutez de nouveaux fichiers dans `_raw_assets/` (textures ambientCG, HDRI Poly Haven, modèles Kenney FBX/GLB, sons WAV/MP3, polices TTF), suivez cette procédure pour **traiter uniquement les nouveaux fichiers** sans écraser les assets déjà présents dans `assets/`.

---

## 1. Où déposer les nouveaux fichiers bruts
- **Archives 3D / textures PBR** → `_raw_assets/` (puis extraire dans `_raw_assets/extracted/<nom>/`)
- **Sons courts (WAV/MP3)** → `_raw_assets/sons/`
- **Musiques / ambiances longues** → `_raw_assets/music/`
- **Polices `.ttf` (+ `OFL.txt`)** → copie directe vers `assets/Interface/fonts/`

---

## 2. Commandes par type d'asset (uniquement les nouveaux)

### A. Modèle 3D (`.fbx`, `.obj`, `.gltf`, `.blend` → `.glb`)
```powershell
$BLENDER = "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"

# Exemple nature (avec alpha pour feuillages) :
& $BLENDER -b -P tools/convert_to_glb.py -- "_raw_assets/extracted/<pack>/fence.fbx" "assets/Models/nature/fence.glb" --center-ground --alpha-clip --tex-size 1024

# Exemple ville :
& $BLENDER -b -P tools/convert_to_glb.py -- "_raw_assets/extracted/<pack>/lamp.fbx" "assets/Models/town/lamp.glb" --center-ground --tex-size 1024

# Exemple véhicule lourd (> 15 000 tris) :
& $BLENDER -b -P tools/convert_to_glb.py -- "_raw_assets/extracted/<pack>/police.glb" "assets/Models/cars/car_police.glb" --decimate-target 12000 --tex-size 1024 --center-ground
```

### B. Textures PBR ambientCG (`_raw_assets/extracted/<Mat>_2K-PNG/` → `assets/Textures/ground/`)
Convertir `Color` → `_albedo.jpg`, `NormalGL` → `_normal.jpg` (jamais `NormalDX`), `Roughness` → `_rough.jpg`, `AmbientOcclusion` → `_ao.jpg` en max 2048×2048 JPG :
```powershell
python -c "
import pathlib; from PIL import Image
src = pathlib.Path('_raw_assets/extracted/Grass001_2K-PNG')
dst = pathlib.Path('assets/Textures/ground')
prefix = 'grass'
maps = {'Color': 'albedo', 'NormalGL': 'normal', 'Roughness': 'rough', 'AmbientOcclusion': 'ao'}
for k, role in maps.items():
    f = next(src.glob(f'*_{k}.*'), None)
    if not f: continue
    im = Image.open(f).convert('RGB')
    if max(im.size) > 2048: im.thumbnail((2048, 2048), Image.Resampling.LANCZOS)
    im.save(dst / f'{prefix}_{role}.jpg', 'JPEG', quality=90, optimize=True)
    print('OK:', f'{prefix}_{role}.jpg')
"
```

### C. Ciel HDRI (`.exr` ou `.hdr` → `assets/Textures/sky/*.hdr` 2K `2048×1024`)
```powershell
$BLENDER = "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"
& $BLENDER -b --python-expr "import bpy; img=bpy.data.images.load(r'_raw_assets/<ciel>.exr'); img.scale(2048,1024); img.file_format='HDR'; img.filepath_raw=r'assets/Textures/sky/town_afternoon.hdr'; img.save()"
```

### D. Effet sonore (`.wav`/`.mp3` → `assets/Sounds/<nom>.wav` mono 44,1 kHz, -3 dB)
```powershell
$FFMPEG = (Get-Command ffmpeg -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source)
if (-not $FFMPEG) { $FFMPEG = (Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse -Filter ffmpeg.exe | Select-Object -First 1).FullName }

# Remplacer le fichier placeholder (ex. bump.wav, horn.wav, brake.wav, win.wav) :
& $FFMPEG -y -i "_raw_assets/sons/<nouveau>.wav" -ac 1 -ar 44100 -af "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-16:TP=-3" -c:a pcm_s16le "assets/Sounds/bump.wav"
```

---

## 3. Mise à jour & vérification finale
1. Mettre à jour [CREDITS.md](../CREDITS.md) (demander la licence si nouveau son/musique ; si CC-BY, ajouter l'attribution dans `CREDITS.md`, `docs/ASSETS.md`, `README.md` et `assets/Interface/credits.txt`).
2. Retirer les éléments résolus de [docs/ASSETS_MANQUANTS.md](../docs/ASSETS_MANQUANTS.md) et documenter les dimensions dans [docs/ASSETS.md](../docs/ASSETS.md).
3. Lancer la vérification automatique :
```powershell
python tools/check_assets.py
```
