# FL27 / REGENS — Sider overlay edition

An editorial **Regen vs Legend carousel inside Sider's overlay**, not a replacement for FL27's native main menu. It presents 11 football-style comparisons, keyboard/gamepad browsing, a detail panel, seven intro images and original anonymous placeholder art. It does not change gameplay, native menus, the EXE, player databases or the game's startup movie.

**Status:** LuaJIT callback simulation and asset checks pass locally. No Windows FL27/Sider installation is available here, so **actual FL27 compatibility, rendering, input and performance are unverified**. Do not consider this a tested native-menu mod. See [research](docs/RESEARCH.md), [art prompts](docs/IMAGE_PROMPTS.md), and [tests and troubleshooting](docs/TESTING.md).

## Install (Windows / FL27)

1. Close FL27 and Sider. Back up `SiderAddons\sider.ini` and any existing files with the names below. Find the Sider directory containing `sider.ini`, commonly FL27's `SiderAddons`.
2. Copy this package's `modules\regens.lua` to `SiderAddons\modules\regens.lua`, and copy the whole `content\regens` folder to `SiderAddons\content\regens`. Merge folders; do not overwrite unrelated files.
3. In the existing `[sider]` section of `sider.ini`, ensure the following settings are enabled (edit existing settings rather than duplicate them), and add the module line **once** alongside other `lua.module` entries:

   ```ini
   lua.enabled = 1
   overlay.enabled = 1
   lua.module = "regens.lua"
   ```

   No `cpk.root` or `livecpk` entry is needed: Sider loads the overlay PNGs directly from disk. No extra Lua modules or LuaJIT extensions are needed. Sider 7.4 is the documented target for per-module colors/alpha; older Sider 7 versions may ignore those options. Do not replace the FL27-bundled Sider or alter its EXE settings just for this mod.
4. Launch via your usual FL27 launcher, open the Sider overlay (usually **Space**) and cycle modules (usually **1**, or **~** backward) until REGENS appears. Keys may differ in your `sider.ini`. The intro starts the first time REGENS actually renders, not at game startup.
5. Browse with **Left/Right** (or Up/Down); **Enter** opens details, **Backspace/Escape** returns. On gamepad, **D-pad/left stick** or **LB/RB** browse, **A** opens, **B** returns. Sider's default triggers can toggle the overlay and change modules. A keyboard key or controller press/movement delivered to this module skips the intro. Sider-reserved overlay/module keys are intercepted before the module and may not skip it.

To avoid game actions while browsing, optionally set the existing `overlay.block-input-when-on = 1` in `sider.ini`. **This is global for every overlay module**, not just REGENS. Restore the previous value afterward if desired. To uninstall, remove the module line and the two copied paths; leave other files/settings intact.

## Configuration and artwork

Edit `content\regens\pairs.txt` with Sider closed and restart it. Each `pair=` line contains six pipe-separated fields: `current|legend|image.png|why|current profile|legend profile`. Names and descriptions are UTF-8; use short lines without `|`. The comparison profiles are qualitative editorial observations, **not measured stats or FL27 ratings**. Replace them with sourced numbers if desired. Image filenames must be simple ASCII names ending `.png` (letters, digits, `_` and `-` only). Add a matching PNG to `cards` and restart. Missing art falls back to `cards\placeholder.png`, or text only if that is also absent.

Replace each named placeholder with a 1920×1080 16:9 PNG; keep the filename. Generator prompts are in [docs/IMAGE_PROMPTS.md](docs/IMAGE_PROMPTS.md). Placeholders are intentionally stylized anonymous silhouettes, not photos or player likenesses. Keep any artwork legally cleared for your intended distribution.

`intro_seconds=7` uses wall-clock seconds (whole-second resolution, approximately 6–7 seconds), sampled while the overlay is visible. Seven pre-rendered images `intro\001.png` through `007.png` play sequentially; replace all seven with your own 1920×1080 PNG frames. `intro_seconds=0` disables the intro; values 1–30 stretch the seven frames across that duration. Missing frames use the placeholder. This is a **low-frame-rate image sequence**, not smooth video playback; Sider's documented overlay has no video player. For a video, extract seven representative frames externally; true smooth video/native intro needs a separately verified FL27 USM/LiveCPK workflow and is not included. `image_width=0.40` is a fraction of screen width. Avoid large values if text overlaps the image.

Sider renders text on the left and **one image on the right**. Consequently there is no genuine multi-image grid, mouse hover, animated glow, smooth transition, or native startup sequence here. Selected text is marked `>` and changing the selected poster is instantaneous. A full animated native menu would require verified game assets/layouts or a separate rendering framework; none is assumed here.

## Package tree

```text
modules/
  regens.lua
content/regens/
  pairs.txt
  cards/
    placeholder.png
    bellingham_zidane.png
    yamal_messi.png
    mbappe_ronaldo.png
    pedri_iniesta.png
    camavinga_makelele.png
    musiala_kaka.png
    endrick_ronaldo.png
    wirtz_ozil.png
    rodrygo_robinho.png
    gavi_xavi.png
    haaland_drogba.png
  intro/
    001.png
    002.png
    003.png
    004.png
    005.png
    006.png
    007.png
docs/
  RESEARCH.md
  IMAGE_PROMPTS.md
  TESTING.md
tools/
  make_placeholders.py
tests/
  test_regens.py
README.md
```
