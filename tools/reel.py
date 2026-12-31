#!/usr/bin/env python3
"""Fabrique un Reel vertical 1080x1920 (MP4 H.264, ~10-14 s) à partir de 3-5 photos.

Usage : python3 reel.py spec.json sortie.mp4

spec.json :
{
  "brand": "clicandsite" | "eps" | "mcs",
  "hook": "3 villages à voir\\nprès de Nice",      # gros titre des 2 premières secondes
  "slides": [{"photo": "chemin.jpg", "label": "Menton", "sub": "La ville du citron"}, ...],
  "end": ["Tout le guide", "clicandsite.fr"],          # carte de fin (2 lignes)
  "audio": "musique.mp3" (facultatif),
  "sec": 2.6                                          # durée par photo (facultatif)
}
Titres d'une seule couleur (pas de texte bicolore). Polices dans ./fonts/.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "fonts")

BRANDS = {
    "clicandsite": dict(title=("young-serif-latin-400-normal.ttf", 92), text=("public-sans-latin-600-normal.ttf", 44),
                        bold=("public-sans-latin-700-normal.ttf", 40), accent=(214, 160, 72), bg=(20, 50, 76), name="Clic&Site"),
    "eps": dict(title=("playfair-display-600.ttf", 92), text=("inter-500.ttf", 42), bold=("inter-600.ttf", 34),
                accent=(201, 168, 106), bg=(8, 8, 10), name="ELITE PRESTIGE SERVICES"),
    "mcs": dict(title=("bricolage-800.ttf", 96), text=("figtree-latin-500.ttf", 44), bold=("figtree-latin-700.ttf", 40),
                accent=(255, 176, 32), bg=(13, 16, 32), name="Mycreativesite"),
}


def font(spec, size=None):
    return ImageFont.truetype(os.path.join(F, spec[0]), size or spec[1])


def fit_lines(draw, text, fnt, maxw):
    out = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=fnt) <= maxw or not cur:
                cur = t
            else:
                out.append(cur); cur = w
        out.append(cur)
    return out


def shadow_text(img, xy, text, fnt, fill, anchor="la"):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + 3, xy[1] + 4), text, font=fnt, fill=(0, 0, 0, 170), anchor=anchor)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(img).text(xy, text, font=fnt, fill=fill, anchor=anchor)


def gradient(top_a=150, bottom_a=210, color=(0, 0, 0)):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = g.load()
    for y in range(H):
        a = 0
        if y < 520:
            a = int(top_a * (1 - y / 520))
        if y > H * 0.55:
            a = max(a, int(bottom_a * min(1, (y - H * 0.55) / (H * 0.35))))
        for x in range(W):
            px[x, y] = (*color, a)
    return g


def overlay_slide(b, label, sub, hook=None):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img.alpha_composite(GRAD)
    d = ImageDraw.Draw(img)
    # marque en haut
    nf = font(b["bold"], 34 if b is not BRANDS["eps"] else 26)
    shadow_text(img, (W // 2, 120), b["name"], nf, (255, 255, 255, 235), anchor="mm")
    if hook:
        tf = font(b["title"])
        lines = fit_lines(d, hook, tf, W - 140)
        y = 330
        for ln in lines:
            shadow_text(img, (W // 2, y), ln, tf, (255, 255, 255, 255), anchor="mm"); y += int(b["title"][1] * 1.18)
    if label:
        lf = font(b["title"], 88)
        y = H - 660
        for ln in fit_lines(d, label, lf, W - 140):
            shadow_text(img, (W // 2, y), ln, lf, (255, 255, 255, 255), anchor="mm"); y += 104
        d.rectangle([W // 2 - 50, y - 30, W // 2 + 50, y - 24], fill=(*b["accent"], 255))
        if sub:
            sf = font(b["text"])
            y += 30
            for ln in fit_lines(d, sub, sf, W - 160):
                shadow_text(img, (W // 2, y), ln, sf, (235, 238, 242, 255), anchor="mm"); y += 58
    return img


def end_card(b, lines):
    img = Image.new("RGBA", (W, H), (*b["bg"], 255))
    d = ImageDraw.Draw(img)
    nf = font(b["bold"], 34 if b is not BRANDS["eps"] else 26)
    d.text((W // 2, 140), b["name"], font=nf, fill=(255, 255, 255, 220), anchor="mm")
    tf = font(b["title"])
    y = H // 2 - 80
    d.text((W // 2, y), lines[0], font=tf, fill=(255, 255, 255, 255), anchor="mm")
    d.rectangle([W // 2 - 60, y + 80, W // 2 + 60, y + 88], fill=(*b["accent"], 255))
    if len(lines) > 1:
        d.text((W // 2, y + 170), lines[1], font=font(b["bold"], 54), fill=(*b["accent"], 255), anchor="mm")
    d.text((W // 2, H - 260), "Abonnez-vous pour la suite", font=font(b["text"], 40), fill=(220, 224, 232, 255), anchor="mm")
    return img


def main(spec_path, out):
    global GRAD
    s = json.load(open(spec_path))
    b = BRANDS[s.get("brand", "clicandsite")]
    sec = float(s.get("sec", 2.6))
    GRAD = gradient()
    tmp = tempfile.mkdtemp()
    parts = []
    for i, sl in enumerate(s["slides"]):
        # photo recadrée 9:16 un peu plus grande pour le zoom lent
        ph = Image.open(sl["photo"]).convert("RGB")
        r = max(W * 1.12 / ph.width, H * 1.12 / ph.height)
        ph = ph.resize((int(ph.width * r), int(ph.height * r)), Image.LANCZOS)
        cx, cy = ph.width // 2, ph.height // 2
        ph = ph.crop((cx - int(W * 0.56), cy - int(H * 0.56), cx + int(W * 0.56), cy + int(H * 0.56)))
        pp = os.path.join(tmp, f"p{i}.jpg"); ph.save(pp, quality=92)
        ov = overlay_slide(b, sl.get("label"), sl.get("sub"), s.get("hook") if i == 0 else None)
        op = os.path.join(tmp, f"o{i}.png"); ov.save(op)
        d = sec + (0.8 if i == 0 else 0)
        frames = int(d * 30)
        z = "1.0+0.07*on/%d" % frames if i % 2 == 0 else "1.07-0.07*on/%d" % frames
        seg = os.path.join(tmp, f"s{i}.mp4")
        # zoom lent calculé image par image avec une précision sous-pixel (zoompan arrondit au pixel → image qui tremble)
        ovr = Image.open(op).convert("RGBA")
        pw, phh = ph.width, ph.height
        enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", "30", "-i", "-", "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                                "-crf", "18", seg], stdin=subprocess.PIPE)
        for f in range(frames):
            t = f / max(frames - 1, 1)
            t = t * t * (3 - 2 * t)  # départ et arrivée en douceur
            zz = 1.0 + 0.07 * t if i % 2 == 0 else 1.07 - 0.07 * t
            bw, bh = pw / zz, phh / zz
            x0, y0 = (pw - bw) / 2, (phh - bh) / 2
            fr = ph.transform((W, H), Image.EXTENT, (x0, y0, x0 + bw, y0 + bh), Image.BICUBIC).convert("RGBA")
            fr.alpha_composite(ovr)
            enc.stdin.write(fr.convert("RGB").tobytes())
        enc.stdin.close()
        if enc.wait() != 0:
            raise RuntimeError("ffmpeg segment")
        parts.append((seg, d))
    ec = end_card(b, s.get("end", ["", ""]))
    ep = os.path.join(tmp, "end.png"); ec.convert("RGB").save(ep)
    seg = os.path.join(tmp, "send.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", ep, "-t", "2.4", "-r", "30", "-vf", "format=yuv420p",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", seg], check=True)
    parts.append((seg, 2.4))
    # fondus enchaînés
    inputs, filt, last, off = [], "", "0:v", 0.0
    for p, _ in parts:
        inputs += ["-i", p]
    xf = 0.4
    for k in range(1, len(parts)):
        off += parts[k - 1][1] - xf
        filt += f"[{last}][{k}:v]xfade=transition=fade:duration={xf}:offset={off:.2f}[x{k}];"
        last = f"x{k}"
    total = sum(d for _, d in parts) - xf * (len(parts) - 1)
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inputs
    audio = s.get("audio")
    if audio:
        cmd += ["-i", audio]
    cmd += ["-filter_complex", filt.rstrip(";"), "-map", f"[{last}]"]
    if audio:
        cmd += ["-map", f"{len(parts)}:a", "-af", f"afade=t=out:st={total-1.2:.2f}:d=1.2", "-c:a", "aac", "-b:a", "160k"]
    else:
        # piste audio silencieuse (Instagram préfère une piste audio)
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"] if False else []
    cmd += ["-t", f"{total:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", "-r", "30", out]
    subprocess.run(cmd, check=True)
    print(out, f"{total:.1f}s", os.path.getsize(out) // 1024, "Ko")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
