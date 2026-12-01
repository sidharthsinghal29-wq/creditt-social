#!/usr/bin/env python3
"""Animated 9:16 Instagram reel in Creditt brand.

Usage: python3 tools/make_reel.py <config.json> <out.mp4>

config.json:
{
  "slides": [
    {"kicker": "Rates update", "big": "4.85%", "text": "RBA cash rate after five rises in 2026"},
    {"kicker": "Coming up", "text": "The RBA meets 7-8 December"},
    {"kicker": "Before then", "points": ["Check your repayments", "Build an offset buffer", "Ask for a rate review"]},
    {"cta": true, "text": "Free chat: creditt.com.au"}
  ],
  "footer": "General information only. Not personal advice.",
  "seconds_per_slide": 3.6
}
Each slide animates in (text rises and fades, numbers count up, points appear one by one).
Needs Pillow and ffmpeg. Fonts: Inter in /usr/share/fonts/opentype/inter/.
"""
import json, re, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
PURPLE, INDIGO = "#4B1F68", "#413080"
YELLOW, PEACH, LAV, WHITE = "#FFD15D", "#F19B70", "#D0B7EF", "#FFFFFF"
F = "/usr/share/fonts/opentype/inter/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = os.path.join(ROOT, "brand/creditt/creditt-logo-light-text.png")

def font(name, size):
    return ImageFont.truetype(F + name, size)

def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3

def wrap(d, text, fnt, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur: lines.append(cur)
    return lines

def fade(col, a):
    """blend colour toward background purple by alpha a (0..1)"""
    c = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
    b = tuple(int(PURPLE[i:i + 2], 16) for i in (1, 3, 5))
    return tuple(int(b[i] + (c[i] - b[i]) * a) for i in range(3))

def count_text(big, p):
    m = re.search(r"[\d.]+", big)
    if not m or p >= 1: return big
    s = m.group(0); dec = len(s.split(".")[1]) if "." in s else 0
    v = float(s) * ease(p)
    return big[:m.start()] + f"{v:.{dec}f}" + big[m.end():]

def base(logo, footer, progress):
    im = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(im)
    # soft decorative circles
    d.ellipse((W - 420, -260, W + 260, 420), fill=fade(LAV, 0.12))
    d.ellipse((-300, H - 900, 380, H - 220), fill=fade(PEACH, 0.10))
    # progress bar
    d.rectangle((0, 0, W, 10), fill=fade(LAV, 0.25))
    d.rectangle((0, 0, int(W * progress), 10), fill=YELLOW)
    # footer band
    d.rectangle((0, H - 220, W, H), fill=INDIGO)
    im.paste(logo, (70, H - 220 + (110 - logo.height) // 2 + 10), logo)
    d.text((W - 70, H - 150), "creditt.com.au", font=font("Inter-SemiBold.otf", 38), fill=WHITE, anchor="ra")
    d.text((W // 2, H - 60), footer, font=font("Inter-Medium.otf", 26), fill=LAV, anchor="ms")
    return im, d

def draw_slide(d, s, t, dur):
    x0, maxw = 90, W - 180
    y = 520
    a = ease(t / 0.5)
    rise = int(60 * (1 - a))
    if s.get("cta"):
        d.text((W // 2, 700 + rise), "Questions about your loan?", font=font("Inter-SemiBold.otf", 52), fill=fade(LAV, a), anchor="ms")
        f = font("InterDisplay-ExtraBold.otf", 92)
        yy = 860 + rise
        for line in wrap(d, s.get("text", ""), f, maxw):
            d.text((W // 2, yy), line, font=f, fill=fade(YELLOW, a), anchor="ms"); yy += 110
        d.text((W // 2, yy + 60 + rise), "Call or text 0402 993 545", font=font("Inter-Bold.otf", 54), fill=fade(WHITE, ease((t - 0.6) / 0.5)), anchor="ms")
        return
    if s.get("kicker"):
        d.text((x0, y + rise), s["kicker"].upper(), font=font("Inter-Bold.otf", 40), fill=fade(PEACH, a))
        y += 90
    if s.get("big"):
        f = font("InterDisplay-ExtraBold.otf", 230)
        d.text((x0 - 8, y + rise), count_text(s["big"], t / 1.0), font=f, fill=fade(YELLOW, a))
        y += 280
    if s.get("text"):
        f = font("InterDisplay-ExtraBold.otf", 84 if not s.get("big") else 62)
        lh = 100 if not s.get("big") else 78
        ta = ease((t - (0.35 if s.get("big") else 0)) / 0.5)
        for line in wrap(d, s["text"], f, maxw):
            d.text((x0, y + int(50 * (1 - ta))), line, font=f, fill=fade(WHITE, ta)); y += lh
        y += 40
    for i, pt in enumerate(s.get("points", [])):
        pa = ease((t - 0.35 - i * 0.45) / 0.4)
        if pa <= 0: break
        f = font("Inter-SemiBold.otf", 58)
        dx = int(40 * (1 - pa))
        d.ellipse((x0 + dx, y + 18, x0 + dx + 30, y + 48), fill=fade(PEACH, pa))
        for j, line in enumerate(wrap(d, pt, f, maxw - 70)):
            d.text((x0 + 60 + dx, y + j * 70), line, font=f, fill=fade(WHITE, pa))
        y += 70 * len(wrap(d, pt, f, maxw - 70)) + 40

def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    slides = cfg["slides"]
    dur = float(cfg.get("seconds_per_slide", 3.6))
    footer = cfg.get("footer", "General information only. Not personal advice.")
    logo = Image.open(LOGO).convert("RGBA")
    lh = 70
    logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    n_total = int(len(slides) * dur * FPS)
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
                             "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", out],
                            stdin=subprocess.PIPE)
    for k in range(n_total):
        si = min(int(k / (dur * FPS)), len(slides) - 1)
        t = (k - si * dur * FPS) / FPS
        im, d = base(logo, footer, (k + 1) / n_total)
        draw_slide(d, slides[si], t, dur)
        proc.stdin.write(im.tobytes())
        if k == int((si + 0.95) * dur * FPS):
            im.save(out.replace(".mp4", f"-frame{si + 1}.jpg"), quality=85)
    proc.stdin.close(); proc.wait()
    # cover image = last frame of slide 1
    print("wrote", out)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
