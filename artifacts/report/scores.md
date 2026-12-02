# Thumbnail Scorecard

Heuristic only: these scores rank variants against each other, they do not predict CTR.
Check the contact sheet at the 168px size before deciding.

| Rank | File | Total | Contrast /25 | Saturation /15 | Brightness /10 | Legibility /25 | Clutter /15 | Spec /10 |
|---|---|---|---|---|---|---|---|---|
| 1 | good.png | 100.0 | 25.0 | 15.0 | 10.0 | 25.0 | 15.0 | 10.0 |
| 2 | cluttered.png | 72.1 | 10.2 | 15.0 | 10.0 | 18.0 | 8.9 | 10.0 |
| 3 | muted.png | 42.2 | 2.9 | 0.0 | 10.0 | 14.3 | 5.0 | 10.0 |

## 1. good.png - 100.0/100

Verdict: Strong candidate - clear at small size; check the contact sheet and ship if the subject reads.

- Contrast: 25.0/25 (luminance stddev 94.8, light/dark separation 0.91)
- Saturation: 15.0/15 (mean HSV saturation 173.0)
- Brightness balance: 10.0/10 (mean luminance 119.5)
- Legibility at small size: 25.0/25 (edge retained at 168px 1.0, small-size edge energy 18.0)
- Clutter: 15.0/15 (edge density 0.012; healthy band 0.01-0.03)
- Spec: 10.0/10 (1280x720, 16:9; file 7 KB < 2 MB)

## 2. cluttered.png - 72.1/100

Verdict: Usable - weakest point is clutter; fix that before deciding.

- Contrast: 10.2/25 (luminance stddev 33.2, light/dark separation 0.25)
- Saturation: 15.0/15 (mean HSV saturation 77.4)
- Brightness balance: 10.0/10 (mean luminance 117.5)
- Legibility at small size: 18.0/25 (edge retained at 168px 1.0, small-size edge energy 38.7)
- Clutter: 8.9/15 (edge density 0.059; healthy band 0.01-0.03)
- Spec: 10.0/10 (1280x720, 16:9; file 86 KB < 2 MB)

## 3. muted.png - 42.2/100

Verdict: Weak - weakest point is saturation; rework rather than publish as-is.

- Contrast: 2.9/25 (luminance stddev 7.8, light/dark separation 0.11)
- Saturation: 0.0/15 (mean HSV saturation 0.0)
- Brightness balance: 10.0/10 (mean luminance 127.8)
- Legibility at small size: 14.3/25 (edge retained at 168px 1.0, small-size edge energy 5.4)
- Clutter: 5.0/15 (edge density 0.005; healthy band 0.01-0.03)
- Spec: 10.0/10 (1280x720, 16:9; file 6 KB < 2 MB)
