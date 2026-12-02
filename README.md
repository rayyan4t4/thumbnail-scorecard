# Thumbnail Scorecard

An agent skill that batch-ranks YouTube thumbnail variants offline, with a transparent scoring rubric and a contact sheet at real display sizes.

## The problem

Thumbnail choice is guesswork. A creator makes three or four variants, stares at them at full size on a big monitor, and picks by gut feel — but viewers meet the thumbnail at about 168 px wide, in a crowded feed, next to ten competitors. The variant that looks best full-screen is often the one that turns to mush at feed size. Online thumbnail testers fix part of this, but they score one uploaded image at a time, on someone else's server, with an opaque AI score you cannot question, repeat, or run over a whole folder.

## How this is better

- **Offline** — everything runs locally with Python 3 + Pillow. No uploads, no accounts, no API keys.
- **Batch** — point it at a folder and it scores and ranks every variant (jpg, png, webp) in one run.
- **Transparent rubric** — every point is published and reproducible: Contrast 25, Saturation 15, Brightness balance 10, Legibility-at-small-size 25, Clutter 15, Spec 10 — total 100. No black box.
- **Contact sheet** — each variant rendered at 336 px and 168 px wide plus a grayscale copy, labelled with filename and score, so you judge variants at the sizes viewers actually see.
- **Honest** — the score is a heuristic for ranking variants against each other, not a CTR prediction, and the skill says so.

## Usage

```bash
# score a folder of variants
python3 scripts/score_thumbs.py path/to/variants --out report/

# generate three synthetic sample thumbnails to try it out
python3 examples/make_samples.py --out samples
python3 scripts/score_thumbs.py samples --out report/
```

Outputs in the report folder:

- `scores.md` — ranked table, a per-image breakdown of all six subscores with the raw measurements behind them, and a one-line verdict per image.
- `contact-sheet.png` — every variant at 336 px and 168 px plus a grayscale copy, labelled with filename and score.

Non-16:9 images are handled gracefully: their spec subscore is reduced and the report notes that YouTube will crop or letterbox them.

## Install as an agent skill

Copy `SKILL.md`, `skill.yaml`, `scripts/` and `examples/` into your agent's custom-skills folder as `thumbnail_scorecard/`.

## Keywords

youtube thumbnail, ctr, thumbnail tester, thumbnail analyzer, agent skill
