"""Render the weekly Creditt 'Rate of the Week' card (1080x1350 PNG).

Usage: python3 tools/render_rate_of_week.py <spec.json> <out.png>
spec: {"as_at": "...", "rates": [{"label","rate","comparison","lender","product","conditions"}], ...}
"""
import json
import sys
from PIL import Image, ImageDraw, ImageFont

F = '/usr/share/fonts/opentype/inter/'
LOGO = 'site/images/creditt-logo-light-text.png'
W, H, M = 1080, 1350, 64
PURPLE, FOOT, YEL, PEACH, LAV, CARD = '#4B1F68', '#413080', '#FFD15D', '#F19B70', '#D0B7EF', '#5A2C7A'

WARN = ("Comparison rate calculated on a secured loan of $150,000 over 25 years. WARNING: This comparison "
        "rate is true only for the examples given and may not include all fees and charges. Different terms, "
        "fees or other loan amounts might result in a different comparison rate.")
DISC = ("Sidharth Singhal is a Credit Representative (CRN 533758) of Lendi Group Distribution Pty Ltd, trading as "
        "Aussie, Australian Credit Licence 246786. General information only, not personal advice. Lending "
        "criteria, fees and charges apply.")


def font(n, s):
    return ImageFont.truetype(F + n, s)


def wrap(d, text, f, w):
    words, lines, cur = text.split(), [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if d.textlength(t, font=f) <= w:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    return lines


def fit(d, text, name, size, w):
    f = font(name, size)
    while d.textlength(text, font=f) > w:
        size -= 1
        f = font(name, size)
    return f


def main(spec_path, out):
    s = json.load(open(spec_path))
    im = Image.new('RGB', (W, H), PURPLE)
    d = ImageDraw.Draw(im)
    d.ellipse((W - 210, -150, W + 70, 110), fill=FOOT)
    d.ellipse((W - 165, 30, W - 105, 90), fill=PEACH)
    d.rectangle((W - 290, 50, W - 250, 90), fill=LAV)

    d.text((M, 64), 'RATE OF THE WEEK', font=font('InterDisplay-ExtraBold.otf', 64), fill=YEL)
    d.text((M, 146), 'Owner-occupied · principal & interest', font=font('Inter-SemiBold.otf', 32), fill=LAV)

    y = 214
    cw = W - 2 * M
    for r in s['rates']:
        ch = 346
        d.rounded_rectangle((M, y, W - M, y + ch), radius=28, fill=CARD)
        x = M + 40
        d.text((x, y + 30), r['label'].upper(), font=font('Inter-Bold.otf', 30), fill=PEACH)
        rf = font('InterDisplay-ExtraBold.otf', 120)
        d.text((x, y + 66), r['rate'], font=rf, fill='white')
        cf = fit(d, 'Comparison rate ' + r['comparison'], 'Inter-Bold.otf', 60, cw - 80)
        assert cf.size >= 60, 'comparison rate font below half of rate size'
        d.text((x, y + 196), 'Comparison rate ' + r['comparison'], font=cf, fill=YEL)
        lf = fit(d, r['lender'] + ' · ' + r['product'], 'Inter-SemiBold.otf', 30, cw - 80)
        d.text((x, y + 270), r['lender'] + ' · ' + r['product'], font=lf, fill='white')
        kf = fit(d, r['conditions'], 'Inter-Medium.otf', 26, cw - 80)
        d.text((x, y + 308), r['conditions'], font=kf, fill=LAV)
        y += ch + 20

    d.text((M, y + 2), s['as_at_line'], font=font('Inter-SemiBold.otf', 30), fill='white')
    y += 52
    d.text((M, y), 'Sid Singhal · 0402 993 545 · creditt.com.au', font=font('Inter-Bold.otf', 36), fill=YEL)
    y += 64
    sf = font('Inter-Regular.otf', 17)
    for para in (WARN, DISC):
        for ln in wrap(d, para, sf, cw):
            d.text((M, y), ln, font=sf, fill=LAV)
            y += 23
        y += 6

    lg = Image.open(LOGO).convert('RGBA')
    lh = 52
    lg = lg.resize((int(lg.width * lh / lg.height), lh), Image.LANCZOS)
    ly = H - 40 - lh
    assert y < ly - 10, 'small print overlaps logo (y=%d)' % y
    im.paste(lg, (M, ly), lg)
    ff = font('Inter-SemiBold.otf', 24)
    t = 'Sydney-based · Helping Australians nationwide'
    d.text((W - M - d.textlength(t, font=ff), ly + 14), t, font=ff, fill=LAV)
    im.save(out)
    print('saved', out, 'text bottom', y)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
