# Making themes like Starchy

Guide for Claude (and people) working on this theme, or making a new Omarchy theme in the same style: one small palette, flat 2D line art on near-black, and wallpapers that draw themselves in.

Commands run from the repo root unless they say otherwise.

## What's here

| Path | What it is |
|---|---|
| `colors.toml` | The palette. Omarchy generates every app's colours from it |
| `backgrounds/NN-name.png` | Wallpapers, 3744×2496, shown in number order |
| `backgrounds/intros/NN-name.mp4` | Intro for the wallpaper with the same file name |
| `extras/wallpapers/wallpaper-source.py` | Draws the wallpapers and intros |
| `extras/mpv`, `extras/fastfetch` | Optional configs, copied by hand |
| `media/`, `preview.png` | Pictures for the README |

## Design rules

- **Five stripes, always in this order:** navy `#304c7a`, blue `#6a92cf`, gold `#d7a64b`, orange `#e06236`, red `#c82337`. A new theme can use other colours, but pick one ordered set and use it everywhere.
- **Flat and 2D.** No 3D renders, rockets or moving planets. The stripes are the subject.
- **The background is black, not grey or navy.** Contour lines and stars stay faint.
- **One idea per wallpaper:** a loop, a crossing, a helix. It should be recognisable as a thumbnail.
- **Intros start small and grow.** Thin threads run in with glowing, wiggling tips, then swell to full width and settle. `stripes` is the one exception: it rises from below at full width.
- **Intros play once and stop.** About 4 to 5 seconds, no sound, ending on the still picture.
- **Keep text readable.** Check the bar's text against the stripes behind it.
- **Only original artwork.** Inspiration is fine; game logos, emblems, screenshots and files are not. Keep the README's unofficial-fan-project disclaimer.

## Make a new theme

1. Create `~/.config/omarchy/themes/<slug>/`. `tea-house` shows up as "Tea House".
2. Copy this `colors.toml` into it and change the values. Keep every key. Aim for 7:1 contrast between `foreground` and `background`, and at least 3:1 for the accent and other colours.
3. For the striped window border, set `hyprland_active_border` to several colours and an angle, as this theme does.
4. Put wallpapers in `backgrounds/`, and any intros in `backgrounds/intros/`.
5. Check it without applying it, open the image it prints, and fix what it lists:

   ```bash
   omarchy agent look theme ~/.config/omarchy/themes/<slug>
   ```

6. Apply it:

   ```bash
   omarchy theme set <slug>
   ```

Make it a theme of its own. Don't edit anything in `/usr/share/omarchy`: updates overwrite it.

## Add a wallpaper

The script needs Python with pycairo and NumPy, plus ffmpeg for intros. It draws on a 1560×1040 canvas and scales up, so use those coordinates.

1. In `wallpaper-source.py`, add a function named after the wallpaper. It takes a cairo context and the time in seconds. For stripes that follow one path, this is all it takes:

   ```python
   # 'l' is a straight (length). 'a' is an arc (radius, turn): positive turns clockwise.
   WV=path(-60,300,0,[('l',500),('a',300,math.pi/3),('l',400),('a',300,-math.pi/3),('l',700)])
   def wave(c,t): bundle(c,t,WV,48,38,1.6,1.7)   # spacing, width, run-in seconds, when it starts to grow
   ```

2. Register the name in two places:
   - `SEEDS`: two random seeds, for the contour lines and the stars, such as `'wave':(90,40)`
   - `LEN`: intro length in seconds, such as `'wave':4.1`

   `SPARK` is optional and places the larger stars by hand. Add the name to the list at the top of the file too.
3. Draw the still first, since it takes seconds, and look at it before rendering the intro:

   ```bash
   python3 extras/wallpapers/wallpaper-source.py still wave backgrounds/19-wave.png
   python3 extras/wallpapers/wallpaper-source.py intro wave backgrounds/intros/19-wave.mp4
   ```

4. Watch the whole intro. Its last frame must match the still, or the picture jumps when the video ends. If it is still moving, raise `LEN`.
5. Make the thumbnail, then add it to the README gallery and update the wallpaper count:

   ```bash
   magick backgrounds/19-wave.png -resize 480x media/thumbs/19-wave.webp
   ```

Useful helpers:

- `path`, `bezier`, `curve`: build a line to follow
- `bundle`: all five stripes along one path. Set `edge` for a black outline where stripes cross
- `comet`: a single stripe, for designs where each one goes its own way
- `growth`, `rush`, `pop`, `smooth`: timing
- `star4`, `bigstar`, `disc`, `ring`: details

Script names have no hyphens, so some differ from the file names: `starmap` is `05-star-map`, and `gravitywell` is `12-gravity-well`.

Intros are 2496×1664 at 60 fps. Rendering is heavy, so do one or two at a time and leave `procs` low.

## Things that catch people out

- **The intro must have the same name as its wallpaper.** `backgrounds/03-loop.png` plays `backgrounds/intros/03-loop.mp4`. No plugin is needed. `omarchy theme bg intro enable` turns intros on if they're off.
- **Themes installed from a repo can't run code.** Omarchy drops `*.lua`, `alacritty.toml`, `foot.ini`, `ghostty.conf`, `kitty.conf` and `vscode.json`, and makes its own from `colors.toml`. Put border colours in `colors.toml`, and anything else in `extras/` with copy steps in the README.
- **The repo name sets the theme name.** `omarchy-starchy-theme` installs as `starchy`. The mpv script checks for that name before using the five colours, so change it there if you rename the theme.
- **Stripe colours are written in several files:** the wallpaper script, `extras/mpv/scripts/stripes.lua` and `extras/fastfetch/starchy.jsonc`, as well as `colors.toml`. Change them together.
- **Animated previews smear if compressed hard.** Make `media/preview.webp` as a lossless WebP straight from the intros, not from another video. Keep it around 600px wide and under 10 MB.

## Before publishing

- `omarchy agent look theme .` says `problems: none`.
- Every wallpaper has an intro and a thumbnail with the same name, and the README count is right.
- Screenshots and configs show no names, addresses, private files or notifications.
- Credits, disclaimer and license are still correct.
- Ask before pushing: this repo is public.
