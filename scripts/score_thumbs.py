#!/usr/bin/env python3
import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageStat

EXTS = {".jpg", ".jpeg", ".png", ".webp"}
SMALL_W = 168


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def band(x, lo, hi, peak_lo, peak_hi):
    if peak_lo <= x <= peak_hi:
        return 1.0
    if x < peak_lo:
        return clamp((x - lo) / (peak_lo - lo)) if peak_lo > lo else 0.0
    return clamp((hi - x) / (hi - peak_hi)) if hi > peak_hi else 0.0


def edge_map(gray):
    return gray.filter(ImageFilter.FIND_EDGES)


def edge_stats(gray):
    e = edge_map(gray)
    px = list(e.getdata())
    mean = sum(px) / len(px)
    density = sum(1 for p in px if p > 50) / len(px)
    return mean, density


def score_image(path):
    size_bytes = os.path.getsize(path)
    im = Image.open(path).convert("RGB")
    w, h = im.size
    gray = im.convert("L")
    stat = ImageStat.Stat(gray)
    mean_lum = stat.mean[0]
    std_lum = stat.stddev[0]

    small_h = max(1, round(h * SMALL_W / w))
    small = im.resize((SMALL_W, small_h), Image.LANCZOS)
    small_gray = small.convert("L")

    hsv_stat = ImageStat.Stat(im.convert("HSV"))
    mean_sat = hsv_stat.mean[1]

    e_orig, density = edge_stats(gray)
    e_small, _ = edge_stats(small_gray)

    p10 = sorted(gray.resize((128, 72)).getdata())[int(0.10 * 128 * 72)]
    p90 = sorted(gray.resize((128, 72)).getdata())[int(0.90 * 128 * 72)]
    separation = (p90 - p10) / 255.0
    contrast = 25 * clamp(0.65 * clamp(std_lum / 75.0) + 0.35 * clamp(separation / 0.75))

    saturation = 15 * band(mean_sat, 0, 230, 70, 180)

    brightness = 10 * band(mean_lum, 0, 255, 90, 180)

    retained = clamp(e_small / e_orig) if e_orig > 0 else 0.0
    strength = band(e_small, 0, 55, 14, 28)
    legibility = 25 * clamp(0.3 * retained + 0.7 * strength)

    clutter = 15 * band(density, 0.002, 0.10, 0.01, 0.03)

    ratio = w / h if h else 0
    is_169 = abs(ratio - 16 / 9) < 0.02
    if w == 1280 and h == 720:
        spec = 10.0
        spec_note = "1280x720, 16:9"
    elif is_169:
        spec = 8.0
        spec_note = f"{w}x{h}, 16:9 but not 1280x720"
    else:
        spec = 4.0
        spec_note = f"{w}x{h}, not 16:9 (ratio {ratio:.2f}) - will be cropped/letterboxed by YouTube"
    if size_bytes >= 2 * 1024 * 1024:
        spec = min(spec, 3.0)
        spec_note += f"; file {size_bytes / 1048576:.1f} MB >= 2 MB limit"
    else:
        spec_note += f"; file {size_bytes / 1024:.0f} KB < 2 MB"

    parts = {
        "contrast": round(contrast, 1),
        "saturation": round(saturation, 1),
        "brightness": round(brightness, 1),
        "legibility": round(legibility, 1),
        "clutter": round(clutter, 1),
        "spec": round(spec, 1),
    }
    total = round(sum(parts.values()), 1)
    metrics = {
        "mean_luminance": round(mean_lum, 1),
        "std_luminance": round(std_lum, 1),
        "light_dark_separation": round(separation, 2),
        "mean_saturation": round(mean_sat, 1),
        "edge_density": round(density, 3),
        "edge_retained_small": round(retained, 2),
        "small_edge_energy": round(e_small, 1),
    }
    return {"file": os.path.basename(path), "path": path, "total": total,
            "parts": parts, "metrics": metrics, "spec_note": spec_note,
            "size": (w, h), "bytes": size_bytes}


def verdict(r):
    weakest = min(r["parts"], key=r["parts"].get)
    if r["total"] >= 75:
        return "Strong candidate - clear at small size; check the contact sheet and ship if the subject reads."
    if r["total"] >= 55:
        return f"Usable - weakest point is {weakest}; fix that before deciding."
    if r["total"] >= 40:
        return f"Weak - weakest point is {weakest}; rework rather than publish as-is."
    return f"Poor - weakest point is {weakest}; unlikely to read in a feed."


def make_contact_sheet(ranked, out_path):
    pad, label_h, col_gap = 10, 20, 10
    blocks = []
    width = pad * 2 + 336 + col_gap + 168 + col_gap + 168
    for r in ranked:
        im = Image.open(r["path"]).convert("RGB")
        def resized(tw):
            th = max(1, round(im.height * tw / im.width))
            return im.resize((tw, th), Image.LANCZOS)
        big, small = resized(336), resized(168)
        grey = small.convert("L").convert("RGB")
        block_h = label_h + big.height + pad
        blocks.append((r, big, small, grey, block_h))
    height = pad + sum(b[4] for b in blocks)
    sheet = Image.new("RGB", (width, height), "white")
    d = ImageDraw.Draw(sheet)
    y = pad
    for r, big, small, grey, block_h in blocks:
        d.text((pad, y), f"{r['file']}  score {r['total']:.1f}/100", fill="black")
        y += label_h
        sheet.paste(big, (pad, y))
        sheet.paste(small, (pad + 336 + col_gap, y))
        sheet.paste(grey, (pad + 336 + col_gap + 168 + col_gap, y))
        y += big.height + pad
    sheet.save(out_path)


def main():
    ap = argparse.ArgumentParser(description="Batch-score thumbnail variants with a transparent PIL rubric.")
    ap.add_argument("folder")
    ap.add_argument("--out", default="thumbnail-report")
    args = ap.parse_args()
    if not os.path.isdir(args.folder):
        sys.exit(f"not a folder: {args.folder}")
    files = sorted(os.path.join(args.folder, f) for f in os.listdir(args.folder)
                   if os.path.splitext(f)[1].lower() in EXTS)
    if not files:
        sys.exit(f"no jpg/png/webp images in {args.folder}")
    os.makedirs(args.out, exist_ok=True)
    ranked = sorted((score_image(f) for f in files), key=lambda r: -r["total"])

    lines = ["# Thumbnail Scorecard", "",
             "Heuristic only: these scores rank variants against each other, they do not predict CTR.",
             "Check the contact sheet at the 168px size before deciding.", "",
             "| Rank | File | Total | Contrast /25 | Saturation /15 | Brightness /10 | Legibility /25 | Clutter /15 | Spec /10 |",
             "|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(ranked, 1):
        p = r["parts"]
        lines.append(f"| {i} | {r['file']} | {r['total']:.1f} | {p['contrast']} | {p['saturation']} | "
                     f"{p['brightness']} | {p['legibility']} | {p['clutter']} | {p['spec']} |")
    for i, r in enumerate(ranked, 1):
        p, m = r["parts"], r["metrics"]
        lines += ["", f"## {i}. {r['file']} - {r['total']:.1f}/100", "",
                  f"Verdict: {verdict(r)}", "",
                  f"- Contrast: {p['contrast']}/25 (luminance stddev {m['std_luminance']}, light/dark separation {m['light_dark_separation']})",
                  f"- Saturation: {p['saturation']}/15 (mean HSV saturation {m['mean_saturation']})",
                  f"- Brightness balance: {p['brightness']}/10 (mean luminance {m['mean_luminance']})",
                  f"- Legibility at small size: {p['legibility']}/25 (edge retained at 168px {m['edge_retained_small']}, small-size edge energy {m['small_edge_energy']})",
                  f"- Clutter: {p['clutter']}/15 (edge density {m['edge_density']}; healthy band 0.01-0.03)",
                  f"- Spec: {p['spec']}/10 ({r['spec_note']})"]
    report = os.path.join(args.out, "scores.md")
    with open(report, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    sheet = os.path.join(args.out, "contact-sheet.png")
    make_contact_sheet(ranked, sheet)
    for i, r in enumerate(ranked, 1):
        print(f"{i}. {r['file']}: {r['total']:.1f}/100")
    print(f"wrote {report} and {sheet}")


if __name__ == "__main__":
    main()
