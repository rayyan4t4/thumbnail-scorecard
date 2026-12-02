# Thumbnail Scorecard

## Collect the variants in one folder

- Put every thumbnail variant for the same video in one folder, and only those variants — the ranking is relative to that folder.

- Accept jpg, png and webp files; the script scores every image it finds in the folder.

- Keep the original filenames, because the report and the contact sheet refer to variants by filename.

- Never rename, re-export or compress a variant before scoring, because that changes its spec and saturation scores.

## Run the scorer

- Run `python3 scripts/score_thumbs.py <folder> --out <report-dir>` from this skill's folder.

- Read `scores.md` in the report dir for the ranked table and the per-image breakdown, and open `contact-sheet.png` for the visual check.

- Generate test variants with `python3 examples/make_samples.py --out samples` when you only want to see how the scorer behaves.

- Re-run the scorer after any variant changes instead of editing scores by hand.

## Apply the published rubric — it is the whole score

- Contrast — 25 points: global standard deviation of luminance plus light/dark separation (10th vs 90th percentile). Flat, grey-on-grey images score near zero.

- Saturation — 15 points: mean HSV saturation, full marks only inside the healthy band (about 70–180 of 255). Grey images score zero; neon oversaturation also loses points.

- Brightness balance — 10 points: mean luminance, full marks between about 90 and 180 of 255. Crushed-black or blown-out images lose points.

- Legibility at small size — 25 points: downscale to 168 px wide (a real feed size), then combine how much edge energy is retained versus the original with whether the small-size edge energy sits in the healthy band. Detail that vanishes or turns to mush at 168 px loses points.

- Clutter — 15 points: thresholded edge density at full resolution, full marks in the healthy band 0.01–0.03. Too low reads as empty; too high reads as messy.

- Spec — 10 points: full marks for exactly 1280×720; 8 for the same 16:9 ratio at another size; 4 for a non-16:9 image, with a note that YouTube will crop or letterbox it. A file of 2 MB or more is capped at 3.

- Treat the total as out of 100 and never quote a subscore the script did not produce.

## Read the score honestly

- Say plainly that the score is a transparent heuristic, not an AI prediction and not a CTR forecast — it ranks variants against each other, nothing more.

- Never present the top scorer as guaranteed to win; present it as the strongest candidate and name its weakest subscore.

- Use the one-line verdict and the weakest subscore to say what to fix in the losing variants, not just which one won.

- Weigh subject, face, title and topic yourself — the rubric measures contrast, colour, legibility, clutter and spec, and cannot judge whether the image matches the video.

## Check the contact sheet before deciding

- Open `contact-sheet.png` and judge each variant at its 168 px copy first, because that is closest to how it appears in a feed.

- Check the grayscale copy as well: if the subject does not read in grayscale, its contrast is doing less than its colour suggests.

- Only pick the winner after the small-size and grayscale checks, and say so when the sheet overturns the numeric ranking.

- Keep the report and the contact sheet with the project so a later variant can be scored against the same field.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Score at least three variants; a two-way ranking hides how close the field is.

- Fix only the weakest subscore and re-score, rather than redesigning a variant from scratch.

- Combine this ranking with a real upload test later — the scorecard chooses what to test, it does not replace testing.
