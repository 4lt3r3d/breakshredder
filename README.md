# BREAKSHREDDER

Drop in a video, get a drill'n'bass / breakcore audiovisual re-edit of it.
Runs entirely in your browser: nothing to install, and your video never leaves your computer.

**Open it:** https://4lt3r3d.github.io/breakshredder/ (a recent Chrome, Edge or other Chromium browser works best)

## Use

1. Paste a link or drop a video file on the page (or press **Open** to choose one). MP4 and WebM work best.
   Direct links to a video file load straight in. For YouTube, TikTok and other video sites, a pop-up offers to fetch it.
2. Optionally set In and Out, then press **Analyze**.
3. In Break engine: **Play** to hear the arrangement. **Preview** (Audio only / Video only / Audio + video) makes the
   chopped version and plays it in the screen at the top, so you can see and hear it before saving.
4. **Save** at the bottom right downloads it: Audio only (WAV), Video only (silent MP4) or Audio + video (MP4).
   Saving right after a preview of the same thing is instant.

## Save your progress

- **Export progress** (bottom right) saves everything you made to a `.json` file in your Downloads folder:
  the video, the arrangement (including regenerated and locked bars), BPM, bars, seed, song form, every slider,
  the mixer, the instrument switches and the sound panels.
- **Load progress** opens that file and puts it all back. Drop the same video file too (before or after): the page
  analyzes the same section again and restores everything, including your slice tags, locks and deletes.

## Use your own sounds

The added drum kit (off by default, switch it on in the page) plays the `.wav` files in `drumnbasskit\`.
Files are found by name and number, counting from 1 with no gaps:

| Drum | File |
|---|---|
| Kick | `drumnbasskit\kicks\kick N.wav` |
| Snare | `drumnbasskit\snares & claps\snare N.wav` |
| Clap | `drumnbasskit\snares & claps\clap N.wav` |
| Closed hat | `drumnbasskit\hi hats\hat N.wav` |
| Open hat | `drumnbasskit\hi hats\open hat N.wav` |
| Percs | `drumnbasskit\percs\perc N.wav` |

- **Add a sound:** save it as the next number (for example `kick 31.wav` if there are 30 kicks). Its slider in the Drums panel goes up to the new number.
- **Replace a sound:** overwrite a file with your own under the same name.
- Then double-click `kit_list.bat` (it updates `drumnbasskit\index.json`, the list the page reads) and push to GitHub.

## Links from video sites (the downloader)

Browsers never let a page download from YouTube and similar sites directly. The page can use a **cobalt** instance
(https://github.com/imputnet/cobalt) to fetch the video and open it without leaving the page. Put the instance's
address in `DOWNLOADER` near the top of the script in `index.html` (it must allow requests from this site).
With no instance set, the pop-up copies the link and sends you to cobalt.tools; save the video there and drop it here.

## Run your own copy

The site is plain files. To try changes before pushing, run `python -m http.server 8000` in this folder and open
http://localhost:8000 (opening index.html by double-click will not load the drum kit).

The old local version (YouTube links, Python server: `app.py`, `render.py`, `analyze.py`, `start.bat`) is still in the
folder but the page no longer uses it.

## For whoever continues the build

Read `HANDOFF.md` (current state, rules, next steps) and `BUILD_PROMPT.md` (original spec).

## Note

For personal, experimental use. Output made from copyrighted sources is for private use only.
