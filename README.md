# Starchy

Starfield + Omarchy. A dark space theme for [Omarchy](https://omarchy.org) built around five stripes: navy, blue, gold, orange and red.

![Starchy desktop](media/desktop.png)

## 18 wallpapers that draw themselves in

Each one has an animated intro that plays when the wallpaper loads.

<img src="media/preview.webp" alt="All 18 wallpaper intros playing one after another" width="100%">

## Install

```bash
omarchy theme install https://github.com/Mac-or-Mac/omarchy-starchy-theme.git
```

That gives you the colours, the wallpapers and the striped border on the active window. To remove it, switch to another theme and delete `~/.config/omarchy/themes/starchy`.

## Gallery

Click one for the full 3744×2496 picture.

<table>
<tr>
<td align="center"><a href="backgrounds/01-stripes.png"><img src="media/thumbs/01-stripes.webp" alt="Stripes wallpaper"></a><br>Stripes</td>
<td align="center"><a href="backgrounds/02-switchback.png"><img src="media/thumbs/02-switchback.webp" alt="Switchback wallpaper"></a><br>Switchback</td>
<td align="center"><a href="backgrounds/03-loop.png"><img src="media/thumbs/03-loop.webp" alt="Loop wallpaper"></a><br>Loop</td>
</tr>
<tr>
<td align="center"><a href="backgrounds/04-starbound.png"><img src="media/thumbs/04-starbound.webp" alt="Starbound wallpaper"></a><br>Starbound</td>
<td align="center"><a href="backgrounds/05-star-map.png"><img src="media/thumbs/05-star-map.webp" alt="Star map wallpaper"></a><br>Star map</td>
<td align="center"><a href="backgrounds/06-armillary.png"><img src="media/thumbs/06-armillary.webp" alt="Armillary wallpaper"></a><br>Armillary</td>
</tr>
<tr>
<td align="center"><a href="backgrounds/07-ascent.png"><img src="media/thumbs/07-ascent.webp" alt="Ascent wallpaper"></a><br>Ascent</td>
<td align="center"><a href="backgrounds/08-crossing.png"><img src="media/thumbs/08-crossing.webp" alt="Crossing wallpaper"></a><br>Crossing</td>
<td align="center"><a href="backgrounds/09-slingshot.png"><img src="media/thumbs/09-slingshot.webp" alt="Slingshot wallpaper"></a><br>Slingshot</td>
</tr>
<tr>
<td align="center"><a href="backgrounds/10-cascade.png"><img src="media/thumbs/10-cascade.webp" alt="Cascade wallpaper"></a><br>Cascade</td>
<td align="center"><a href="backgrounds/11-orbitals.png"><img src="media/thumbs/11-orbitals.webp" alt="Orbitals wallpaper"></a><br>Orbitals</td>
<td align="center"><a href="backgrounds/12-gravity-well.png"><img src="media/thumbs/12-gravity-well.webp" alt="Gravity well wallpaper"></a><br>Gravity well</td>
</tr>
<tr>
<td align="center"><a href="backgrounds/13-signal.png"><img src="media/thumbs/13-signal.webp" alt="Signal wallpaper"></a><br>Signal</td>
<td align="center"><a href="backgrounds/14-beacon.png"><img src="media/thumbs/14-beacon.webp" alt="Beacon wallpaper"></a><br>Beacon</td>
<td align="center"><a href="backgrounds/15-helix.png"><img src="media/thumbs/15-helix.webp" alt="Helix wallpaper"></a><br>Helix</td>
</tr>
<tr>
<td align="center"><a href="backgrounds/16-infinity.png"><img src="media/thumbs/16-infinity.webp" alt="Infinity wallpaper"></a><br>Infinity</td>
<td align="center"><a href="backgrounds/17-meteors.png"><img src="media/thumbs/17-meteors.webp" alt="Meteors wallpaper"></a><br>Meteors</td>
<td align="center"><a href="backgrounds/18-ridgeline.png"><img src="media/thumbs/18-ridgeline.webp" alt="Ridgeline wallpaper"></a><br>Ridgeline</td>
</tr>
</table>

If you just want the wallpapers, they're all in [`backgrounds`](backgrounds). The animated versions are in [`backgrounds/intros`](backgrounds/intros).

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

The code, configs and original artwork are under the [MIT license](LICENSE). That doesn't cover the Constellation-style emblem, wherever it appears (the wallpapers, intros, terminal art, screenshots and preview), or the *Starfield* name. Those are based on Bethesda's work, so no rights to them are granted here.
