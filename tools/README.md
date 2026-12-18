# Football History Slices: build tools

Everything needed to render the post images and the quiz reel in a fresh session. The posts themselves
(finished PNG and MP4 files) live in the month folders next to this one (`2026-12/`, `2027-01/`, ...).
The Rulebook in the Claude project (`Football-History-Bites/01 Rulebook.md`) is the source of truth for
content, voice and look; these files are only the machinery.

## Set up (once per session)

    cd tools
    npm install                      # fonts: Anton, DM Serif Display, Inter (@fontsource)
    pip install --break-system-packages playwright pillow && playwright install chromium   # only if missing
    ffmpeg must be on the PATH (it is in the Claude sandbox)

The pictogram SVGs (all 12 poses) are in the Claude project under `Football-History-Bites/02 Pictograms/SVG/`.
`pics/` here holds only the three the first batches used. `gen.py` reads `pics/<name>.svg`, so copy
the ones you need into `pics/` first.

## Files

| File | What it is |
| --- | --- |
| `slots.py` | Lists the free posting slots for a Friday batch, with Iasi/London/New York times, weekdays and the third-slot series. Run first. |
| `gen.py` | The template library. Functions: `this_day`, `stat`, `slide`, `tag`, `footer`, `bar`, `pic`, `recolor`, `trophy`, `striker`, `fans`. Builds the launch posts into `build/` when run. |
| `gen2.py` | Batch 2: 21 finished examples of every series (This Day, Stat, Then vs Now, Streets poster and card, Guess Who? clues and answer, Strange But True, Origin Story). Imports `gen`. **Copy it to a new file for each batch and replace the content.** Output goes to `build2/`. |
| `r1.py` | Renders HTML files to 1080 x 1350 PNG: `BD=build2 OD=out2 python3 r1.py name1 name2` (BD = HTML folder, OD = PNG folder). |
| `reel/reel.html` | The Wednesday quiz reel template (14 s). Edit the question, the four options, which option is correct (`oC` is the correct one in the file: the id, the highlight code in `setT`, and the answer card), the answer card text and the note. |
| `reel/rframes.py` | Renders 420 frames (30 fps) of `reel.html` into `reel/frames/`. Run from inside `reel/`. |
| `reel/quiz_audio.m4a` | The approved audio for the quiz reel (Let's Rock + Tick Tock + Bicycle Bell 01, mixed to the template's timing). Keep the reel timings and reuse it unchanged. |
| `mkreview2.py` | Builds the review page HTML for a batch (list of posts with number, slot, images, alt text, caption, sources, note). Copy and adapt it. |
| `schedule.py` | Example of turning the approved posts into a Buffer schedule file and copying the media into the repo with slot-based names. Adapt it. |

## Build the quiz reel

    cd reel && python3 rframes.py
    ffmpeg -y -framerate 30 -i frames/f%04d.png -i quiz_audio.m4a -t 14 -c:v libx264 -preset veryfast -crf 23 \
      -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart quiz.mp4

Check three frames by eye (question, countdown, reveal) and that all four options are the same colour
before the reveal.

## Slideshow reels (reel/slideshow.py)

Builds 1080x1920 multi-panel reels from a data file, for every series except the quiz. `reels_dec21.py` is a
worked example (20 reels). Run from `tools/` with `SCRATCH` set (audio in `$SCRATCH/audio`, output in
`$SCRATCH/out`, still frames in `$SCRATCH/stills`):

    SCRATCH=/some/dir python3 reel/slideshow.py reels_dec21.py [slug ...] --stills   # check layout first
    SCRATCH=/some/dir python3 reel/slideshow.py reels_dec21.py [slug ...]            # render mp4s

`--stills` writes one PNG per panel and prints art/text overlap warnings. A full batch takes about 8 minutes,
so run it in the background. `reel/quiz_dec23.html` is the quiz template with the question of 23 Dec 2026.

Moving pictograms: `ANIM_DIR=dir/anim` points at frames made from the project's `03 Animations/*.mp4` with
`python3 reel/anim.py <dir with mp4s> <dir>/anim celebrate striker_shot ...` (cream, for dark themes) and the same
with `--ink` (dark, folders `<name>_ink`, for the news and cream themes). `reels_dec28.py` shows the pattern: its `fig()` returns an
animation marker, and a closing question or send line is added as the last panel of every reel.

## Conventions

- Media file names: `<date>_<HHMM>_<name>.<ext>` using the day and time the post goes out, in the
  folder of the month it goes out in, for example `2026-12/2026-12-05_0000_dyk-pickles-1.png`.
- URL form for Buffer: `https://raw.githubusercontent.com/footballhistoryslices/media/main/<folder>/<file>`.
- Leave a file in the repo until its post has been sent.
- Look-and-feel rules (palette, pictograms, reels safe area, footer, follow strip) are in the Rulebook.
