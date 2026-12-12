"""
Génère les assets d'interface PNG (icônes 128x128 transparentes, étoiles, cadenas, logo)
et les effets sonores synthétiques manquants (win.wav, bump.wav, brake.wav, horn.wav).

Usage :
    python tools/generate_placeholders.py
"""

import math
import pathlib
import struct
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
IFACE_DIR = ROOT / "assets" / "Interface"
ICONS_DIR = IFACE_DIR / "icons"
SOUNDS_DIR = ROOT / "assets" / "Sounds"

SS = 4  # 4x supersampling for crisp anti-aliased icons
ICON_SZ = 128


def new_canvas(size=ICON_SZ):
    return Image.new("RGBA", (size * SS, size * SS), (0, 0, 0, 0))


def finish_icon(img, out_path, size=ICON_SZ):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    res = img.resize((size, size), Image.Resampling.LANCZOS)
    res.save(out_path, format="PNG")


def star_points(cx, cy, r_outer, r_inner, n=5):
    pts = []
    for i in range(2 * n):
        ang = -math.pi / 2 + i * math.pi / n
        r = r_outer if i % 2 == 0 else r_inner
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def draw_star(filled=True):
    im = new_canvas()
    d = ImageDraw.Draw(im)
    c = ICON_SZ * SS / 2
    pts = star_points(c, c + 12, 210, 92)
    if filled:
        d.polygon(pts, fill=(255, 205, 40, 255), outline=(190, 125, 10, 255), width=16)
        inner = star_points(c, c + 12, 145, 65)
        d.polygon(inner, fill=(255, 232, 110, 180))
    else:
        d.polygon(pts, fill=(95, 105, 120, 90), outline=(160, 170, 185, 220), width=16)
    return im


def draw_lock():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    c = ICON_SZ * SS / 2
    # Shackle
    d.arc([c - 95, 70, c + 95, 260], 180, 360, fill=(210, 220, 235, 255), width=36)
    d.line([(c - 77, 165), (c - 77, 230)], fill=(210, 220, 235, 255), width=36)
    d.line([(c + 77, 165), (c + 77, 230)], fill=(210, 220, 235, 255), width=36)
    # Body
    d.rounded_rectangle([c - 135, 215, c + 135, 445], radius=36, fill=(235, 180, 55, 255), outline=(145, 98, 20, 255), width=14)
    # Keyhole
    d.ellipse([c - 28, 285, c + 28, 341], fill=(55, 45, 35, 255))
    d.polygon([(c - 16, 325), (c + 16, 325), (c + 24, 395), (c - 24, 395)], fill=(55, 45, 35, 255))
    return im


def draw_badge_bg(d, bg=(36, 48, 66, 230), border=(240, 245, 250, 220)):
    s = ICON_SZ * SS
    d.rounded_rectangle([24, 24, s - 24, s - 24], radius=96, fill=bg, outline=border, width=14)


def draw_pause():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d)
    c = ICON_SZ * SS / 2
    d.rounded_rectangle([c - 85, 145, c - 25, 367], radius=18, fill=(255, 255, 255, 255))
    d.rounded_rectangle([c + 25, 145, c + 85, 367], radius=18, fill=(255, 255, 255, 255))
    return im


def draw_play():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d, bg=(42, 138, 86, 240))
    c = ICON_SZ * SS / 2
    d.polygon([(c - 65, 140), (c - 65, 372), (c + 115, c)], fill=(255, 255, 255, 255))
    return im


def draw_next():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d)
    c = ICON_SZ * SS / 2
    d.polygon([(c - 95, 155), (c - 95, 357), (c + 45, c)], fill=(255, 255, 255, 255))
    d.rounded_rectangle([c + 55, 155, c + 98, 357], radius=14, fill=(255, 255, 255, 255))
    return im


def draw_prev():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d)
    c = ICON_SZ * SS / 2
    d.rounded_rectangle([c - 98, 155, c - 55, 357], radius=14, fill=(255, 255, 255, 255))
    d.polygon([(c + 95, 155), (c + 95, 357), (c - 45, c)], fill=(255, 255, 255, 255))
    return im


def draw_restart():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d)
    c = ICON_SZ * SS / 2
    r = 115
    d.arc([c - r, c - r, c + r, c + r], 40, 320, fill=(255, 255, 255, 255), width=34)
    # Arrowhead at ~320 deg
    ax = c + r * math.cos(math.radians(320))
    ay = c + r * math.sin(math.radians(320))
    d.polygon([(ax + 35, ay - 30), (ax - 55, ay - 20), (ax + 5, ay + 55)], fill=(255, 255, 255, 255))
    return im


def draw_hint():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d, bg=(205, 145, 25, 240))
    c = ICON_SZ * SS / 2
    # Bulb
    d.ellipse([c - 85, 115, c + 85, 285], fill=(255, 245, 160, 255))
    d.rectangle([c - 45, 260, c + 45, 325], fill=(255, 245, 160, 255))
    d.rounded_rectangle([c - 48, 330, c + 48, 365], radius=12, fill=(230, 235, 240, 255))
    d.rounded_rectangle([c - 36, 374, c + 36, 400], radius=10, fill=(200, 208, 218, 255))
    return im


def draw_settings():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d)
    c = ICON_SZ * SS / 2
    for i in range(8):
        ang = i * math.pi / 4
        x1 = c + 125 * math.cos(ang)
        y1 = c + 125 * math.sin(ang)
        d.ellipse([x1 - 28, y1 - 28, x1 + 28, y1 + 28], fill=(255, 255, 255, 255))
    d.ellipse([c - 102, c - 102, c + 102, c + 102], fill=(255, 255, 255, 255))
    d.ellipse([c - 52, c - 52, c + 52, c + 52], fill=(36, 48, 66, 255))
    return im


def draw_sound(on=True):
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d)
    c = ICON_SZ * SS / 2
    # Speaker cone
    d.rounded_rectangle([c - 125, c - 45, c - 65, c + 45], radius=12, fill=(255, 255, 255, 255))
    d.polygon([(c - 75, c - 45), (c + 5, c - 105), (c + 5, c + 105), (c - 75, c + 45)], fill=(255, 255, 255, 255))
    if on:
        d.arc([c - 10, c - 70, c + 75, c + 70], -55, 55, fill=(255, 255, 255, 255), width=22)
        d.arc([c + 15, c - 110, c + 125, c + 110], -55, 55, fill=(255, 255, 255, 255), width=22)
    else:
        d.line([(c + 35, c - 55), (c + 125, c + 55)], fill=(255, 95, 95, 255), width=26)
        d.line([(c + 125, c - 55), (c + 35, c + 55)], fill=(255, 95, 95, 255), width=26)
    return im


def draw_home():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    draw_badge_bg(d)
    c = ICON_SZ * SS / 2
    # Roof
    d.polygon([(c, 120), (c - 135, 245), (c + 135, 245)], fill=(255, 255, 255, 255))
    # House body
    d.rounded_rectangle([c - 95, 235, c + 95, 385], radius=14, fill=(255, 255, 255, 255))
    # Door
    d.rounded_rectangle([c - 28, 295, c + 28, 385], radius=10, fill=(36, 48, 66, 255))
    return im


def draw_logo():
    w, h = 900, 260
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # Dark badge background
    d.rounded_rectangle([10, 10, w - 10, h - 10], radius=36, fill=(22, 42, 38, 240), outline=(235, 190, 70, 255), width=6)
    # Mini Rush-Hour style grid emblem on the left
    gx, gy = 48, 52
    d.rounded_rectangle([gx, gy, gx + 156, gy + 156], radius=20, fill=(45, 55, 62, 255), outline=(190, 200, 210, 255), width=4)
    d.rounded_rectangle([gx + 14, gy + 16, gx + 74, gy + 44], radius=8, fill=(235, 175, 45, 255))
    d.rounded_rectangle([gx + 92, gy + 16, gx + 140, gy + 84], radius=8, fill=(65, 145, 225, 255))
    d.rounded_rectangle([gx + 14, gy + 64, gx + 80, gy + 94], radius=8, fill=(225, 55, 50, 255))  # red target car
    d.rounded_rectangle([gx + 14, gy + 110, gx + 124, gy + 140], radius=8, fill=(95, 185, 115, 255))

    # Title text
    font_paths = [
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
    ]
    font_big = None
    font_sub = None
    for fp in font_paths:
        if pathlib.Path(fp).exists():
            font_big = ImageFont.truetype(fp, 86)
            font_sub = ImageFont.truetype(fp, 28)
            break
    if font_big is None:
        font_big = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    d.text((238, 48), "GRIDLOCK", font=font_big, fill=(250, 250, 252, 255))
    d.text((692, 48), "3D", font=font_big, fill=(235, 68, 58, 255))
    d.text((242, 162), "CASSE-TÊTE PARKING EN 3D", font=font_sub, fill=(195, 215, 205, 255))

    IFACE_DIR.mkdir(parents=True, exist_ok=True)
    im.save(IFACE_DIR / "logo.png", format="PNG")


def save_wav_mono(path, samples, sr=44100, target_db=-3.0):
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = np.max(np.abs(samples))
    if peak > 1e-9:
        target_lin = 10.0 ** (target_db / 20.0)
        samples = samples * (target_lin / peak)
    pcm = np.clip(samples * 32767.0, -32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def generate_sounds():
    sr = 44100

    # 1. win.wav : ascending bright arpeggio C5-E5-G5-C6 (~1.2 s)
    notes = [(523.25, 0.0, 0.25), (659.25, 0.14, 0.25), (783.99, 0.28, 0.25), (1046.50, 0.42, 0.75)]
    dur_win = 1.25
    t = np.linspace(0, dur_win, int(sr * dur_win), endpoint=False)
    win_sig = np.zeros_like(t)
    for freq, start, ndur in notes:
        mask = (t >= start) & (t < start + ndur)
        lt = t[mask] - start
        env = np.minimum(1.0, lt / 0.015) * np.exp(-lt * 4.5)
        tone = 0.7 * np.sin(2 * math.pi * freq * lt) + 0.3 * np.sin(2 * math.pi * 2 * freq * lt)
        win_sig[mask] += tone * env
    save_wav_mono(SOUNDS_DIR / "win.wav", win_sig, sr, -3.0)

    # 2. bump.wav : short low thud impact (~0.35 s)
    dur_bump = 0.35
    tb = np.linspace(0, dur_bump, int(sr * dur_bump), endpoint=False)
    freq_sweep = 135.0 * np.exp(-tb * 14.0) + 45.0
    phase = 2 * math.pi * np.cumsum(freq_sweep) / sr
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 0.25, len(tb)) * np.exp(-tb * 28.0)
    bump_sig = np.sin(phase) * np.exp(-tb * 13.0) + noise
    save_wav_mono(SOUNDS_DIR / "bump.wav", bump_sig, sr, -3.0)

    # 3. brake.wav : short tire friction / squeal + low decel (~0.55 s)
    dur_brk = 0.55
    tk = np.linspace(0, dur_brk, int(sr * dur_brk), endpoint=False)
    env_brk = np.sin(math.pi * tk / dur_brk) ** 0.7
    squeal = 0.35 * np.sin(2 * math.pi * (1450 - 350 * tk) * tk) + 0.2 * np.sin(2 * math.pi * (2150 - 400 * tk) * tk)
    raw_n = rng.normal(0, 1.0, len(tk))
    # simple moving average high-pass effect via diff
    hp_n = np.diff(raw_n, prepend=0) * 0.4
    brk_sig = (squeal * 0.5 + hp_n * 0.6) * env_brk
    save_wav_mono(SOUNDS_DIR / "brake.wav", brk_sig, sr, -3.0)

    # 4. horn.wav : dual-tone car horn (~0.45 s)
    dur_h = 0.45
    th = np.linspace(0, dur_h, int(sr * dur_h), endpoint=False)
    env_h = np.minimum(1.0, th / 0.02) * np.minimum(1.0, (dur_h - th) / 0.04)
    # slightly rich saw-like harmonics of 349 Hz (F4) and 440 Hz (A4)
    h1 = sum((1.0 / k) * np.sin(2 * math.pi * 349.23 * k * th) for k in range(1, 5))
    h2 = sum((1.0 / k) * np.sin(2 * math.pi * 440.00 * k * th) for k in range(1, 5))
    horn_sig = (h1 + h2) * env_h
    save_wav_mono(SOUNDS_DIR / "horn.wav", horn_sig, sr, -3.0)


def main():
    finish_icon(draw_star(True), IFACE_DIR / "star.png")
    finish_icon(draw_star(False), IFACE_DIR / "star_empty.png")
    finish_icon(draw_lock(), IFACE_DIR / "lock.png")
    draw_logo()

    icons = {
        "pause.png": draw_pause(),
        "play.png": draw_play(),
        "next.png": draw_next(),
        "prev.png": draw_prev(),
        "restart.png": draw_restart(),
        "hint.png": draw_hint(),
        "settings.png": draw_settings(),
        "sound_on.png": draw_sound(True),
        "sound_off.png": draw_sound(False),
        "home.png": draw_home(),
    }
    for name, im in icons.items():
        finish_icon(im, ICONS_DIR / name)

    generate_sounds()
    print("[generate_placeholders] UI PNGs et sons synthétiques générés avec succès.")


if __name__ == "__main__":
    main()
