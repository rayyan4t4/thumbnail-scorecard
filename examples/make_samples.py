#!/usr/bin/env python3
import argparse
import random

from PIL import Image, ImageDraw


def good():
    im = Image.new("RGB", (1280, 720), (12, 20, 90))
    d = ImageDraw.Draw(im)
    d.rectangle([640, 0, 1280, 720], fill=(255, 205, 0))
    d.ellipse([120, 110, 520, 510], fill=(255, 255, 255), outline=(0, 0, 0), width=14)
    d.rectangle([760, 180, 1180, 540], fill=(220, 30, 30), outline=(0, 0, 0), width=14)
    d.rectangle([90, 580, 620, 670], fill=(0, 0, 0))
    d.rectangle([700, 580, 1190, 670], fill=(255, 255, 255))
    return im


def muted():
    im = Image.new("RGB", (1280, 720), (128, 128, 128))
    d = ImageDraw.Draw(im)
    d.ellipse([120, 110, 520, 510], fill=(142, 142, 142))
    d.rectangle([760, 180, 1180, 540], fill=(115, 115, 115))
    d.rectangle([90, 580, 620, 670], fill=(136, 136, 136))
    d.rectangle([700, 580, 1190, 670], fill=(120, 120, 120))
    return im


def cluttered():
    rng = random.Random(7)
    im = Image.new("RGB", (1280, 720), (110, 110, 110))
    d = ImageDraw.Draw(im)
    for _ in range(900):
        x, y = rng.randrange(1260), rng.randrange(700)
        s = rng.randrange(6, 42)
        c = (rng.randrange(256), rng.randrange(256), rng.randrange(256))
        if rng.random() < 0.5:
            d.rectangle([x, y, x + s, y + s], fill=c)
        else:
            d.ellipse([x, y, x + s, y + s], fill=c)
    for _ in range(2500):
        x, y = rng.randrange(1280), rng.randrange(720)
        d.point((x, y), fill=(rng.randrange(256),) * 3)
    return im


def main():
    ap = argparse.ArgumentParser(description="Generate three synthetic sample thumbnails.")
    ap.add_argument("--out", default="samples")
    args = ap.parse_args()
    import os
    os.makedirs(args.out, exist_ok=True)
    for name, fn in [("good.png", good), ("muted.png", muted), ("cluttered.png", cluttered)]:
        path = os.path.join(args.out, name)
        fn().save(path)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
