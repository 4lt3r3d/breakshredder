# BREAKSHREDDER

Paste a YouTube link, get a drill'n'bass / breakcore audiovisual re-edit of it.
Local tool, runs on your own machine at http://localhost:5077

## Setup

1. Run `install.bat` once. It installs the Python packages (Flask, yt-dlp, numpy, scipy, librosa).
2. Have these in the `bin` folder or on PATH: `ffmpeg.exe`, `ffprobe.exe`, and a JavaScript runtime
   (`deno.exe` or Node) for yt-dlp.
3. Run `start.bat`. The page opens in your browser.

Tools are looked for in `bin` first, then PATH, then the paths in `config.json`.

## Use

1. Paste a link and press Fetch (or click a video in the Cache list).
2. Optionally set In and Out, then press Analyze.
3. In Break engine: Play to hear the arrangement. **Preview** (Audio only / Video only / Audio + video) makes the
   chopped version and plays it in the screen at the top, so you can see and hear it before saving.
4. **Save** at the bottom right downloads it to your computer: Audio only (WAV), Video only (silent MP4) or
   Audio + video (MP4). Saving right after a preview of the same thing is instant.

## Save your progress

- **Export progress** (bottom right) saves everything you made to a `.json` file in your Downloads folder:
  the video, the arrangement (including regenerated and locked bars), BPM, bars, seed, song form, every slider,
  the mixer, the instrument switches and the sound panels.
- **Load progress** opens that file and puts it all back. The video must still be in your Cache; if it is not,
  its link is filled in for you: press Fetch, then Load progress again.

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
- Restart `start.bat` and refresh the page after changing files.

## Folders

- `bin\` helper programs
- `cache\<videoID>\` downloaded source, audio, thumbnails, analysis
- `renders\` finished MP4, WAV, edit list and log for each render

## For whoever continues the build

Read `HANDOFF.md` (current state, rules, next steps) and `BUILD_PROMPT.md` (original spec).

## Note

For personal, experimental use. Output made from copyrighted sources is for private use only.
