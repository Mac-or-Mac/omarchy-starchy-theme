# Starchy

Starfield + Omarchy. A dark space theme for [Omarchy](https://omarchy.org) built around five stripes: navy, blue, gold, orange and red.

![Starchy desktop](media/desktop.png)

There are 18 wallpapers, and each one has an animated intro that draws it in. [Watch them all in 50 seconds](media/transitions.mp4).

## Install

```bash
omarchy theme install https://github.com/Mac-or-Mac/omarchy-starchy-theme.git
```

That gives you the colours, the wallpapers and the striped border on the active window. To remove it, switch to another theme and delete `~/.config/omarchy/themes/starchy`.

## Just the wallpapers

They're in [`backgrounds`](backgrounds), 3744×2496. The animated versions are in [`backgrounds/intros`](backgrounds/intros).

## Extras

These are optional and aren't installed with the theme. Run the commands from `~/.config/omarchy/themes/starchy`. They won't overwrite files you already have.

### mpv progress bar

Replaces mpv's control bar with one that runs through the five colours. On other themes it uses that theme's accent colour.

```bash
mkdir -p ~/.config/mpv/scripts
cp -n extras/mpv/mpv.conf ~/.config/mpv/
cp -n extras/mpv/scripts/stripes.lua ~/.config/mpv/scripts/
```

If you already have an `mpv.conf`, add `osc=no` and `osd-bar=no` to it instead.

### Terminal readout

The "ship systems" screen, made with fastfetch.

```bash
mkdir -p ~/.config/fastfetch
cp -n extras/fastfetch/* ~/.config/fastfetch/
fastfetch -c starchy.jsonc
```

To see it in every new terminal, add that last line to the end of `~/.bashrc`.

### Frosted terminal, rounded corners and sliding workspaces

In `~/.config/foot/foot.ini`:

```ini
[colors-dark]
alpha=0.78
```

In `~/.config/hypr/looknfeel.lua`:

```lua
hl.config({ decoration = { rounding = 12 } })
hl.animation({ leaf = "workspaces", enabled = true, speed = 3, bezier = "easeOutQuint", style = "slide" })
```

### Wallpaper source

[`wallpaper-source.py`](extras/wallpapers/wallpaper-source.py) is the script that draws the wallpapers and their intros. It needs Python with pycairo and NumPy, plus ffmpeg for the intros.

## Also in the screenshot

The bar uses the Station plugin by Yakumy. The apps are Folio, mpv, Omacalc and btop. Omarchy normally shows the striped border only on the active window; it was turned on for every window for the picture.

## Credits and disclaimer

Made with help from Claude.

Starchy is an unofficial fan project inspired by *Starfield*. It is not affiliated with, endorsed by or sponsored by Bethesda Softworks, Bethesda Game Studios, ZeniMax Media or Microsoft, or by Omarchy. *Starfield* and its related names, logos and emblems belong to their respective owners. The emblem in the wallpapers and terminal art is a fan-made redrawing, and no game files are included.

## License

The code, configs and original artwork are under the [MIT license](LICENSE). That doesn't cover the Constellation-style emblem, wherever it appears (the wallpapers, intros, terminal art, screenshots and video), or the *Starfield* name. Those are based on Bethesda's work, so no rights to them are granted here.
