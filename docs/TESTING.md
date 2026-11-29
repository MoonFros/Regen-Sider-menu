# Testing and troubleshooting

## Verification performed here

`tests/test_regens.py` simulates Sider callback registration and LuaJIT state changes (keyboard, controller press/release, intro timing and skips, wrapping, detail/back and missing configuration). Run with Python 3 and `lupa` installed: `python tests/test_regens.py`. It does **not** exercise Sider, Windows file paths as Windows sees them, FL27, GPU rendering or real controllers. Placeholder generator requires Pillow and the DejaVu fonts at the paths in the script; generated PNGs are already bundled, so neither Python nor Pillow is needed to install the mod.

## In-game checklist (still required)

- [ ] Record FL27 game/update version, Sider DLL version, active mods and screen resolution. Back up configuration.
- [ ] Start FL27 normally with Sider; check `SiderAddons\sider.log` for `regens: ready; 11 pairs` and absence of Lua errors.
- [ ] Toggle overlay and cycle to REGENS; verify the 7-frame intro, elapsed time and delivered key/button skip after a clean restart.
- [ ] Browse all 11 posters in both directions and verify wraparound, the highlighted name and filename match, and Enter/Back details.
- [ ] Check D-pad, stick, A/B and LB/RB; try `inputdemo.lua` to identify controller mappings if needed. Confirm game actions are not accidentally triggered; test optional global input blocking and restore it if unwanted.
- [ ] Replace a named placeholder PNG; restart; check aspect ratio and that the correct image appears. Rename it temporarily and verify fallback plus the log message; restore it.
- [ ] Try missing config and invalid pair lines using backups; verify the error/fallback, then restore them. Check a second overlay module and normal game navigation after closing the overlay.
- [ ] Play a normal match, restart game, and inspect log for errors/performance issues. Re-test after game or Sider updates and with other active mods.

## Troubleshooting

**Menu not showing:** This is an overlay, not the game main menu. Verify Sider is running and attached, `lua.enabled` and `overlay.enabled` are 1, the module line is uncommented and in the `[sider]` section, and paths are under the same Sider directory as `sider.ini`. Press the configured toggle, then cycle through all modules. Inspect `sider.log` for `regens` or Lua errors. The intro begins only once this module owns the visible overlay. Restart both programs after editing files.

**Crash or freeze on launch:** Close the game, remove/comment only `lua.module = "regens.lua"`, restart and check whether the problem persists. Restore your backup. Collect `sider.log`, game/Sider versions and active modules. This mod does not patch memory or require LiveCPK. Do not change EXE signatures, overwrite Sider, or disable unrelated mods permanently; isolate conflicts one at a time.

**Image missing or wrong:** Confirm exact `.png` filenames, the `content\regens\cards` location, valid six-field pair lines and UTF-8 config. Check log for `missing card`; Sider only tests file presence, so a corrupt or unsupported PNG may still fail decoding without triggering fallback. Re-export standard RGB PNG, restart Sider (it caches the current image), and test the bundled placeholder. See `image_width` in the config; colors require documented 7.4 overlay options. If text overlaps, shorten descriptions or reduce width.

**Controller does nothing:** Check Sider's `gamepad.ini`, gamepad enabled/mapping and `inputdemo.lua`, and confirm REGENS is the active overlay module. Only one controller generates overlay events. This module handles gamepad events directly, so Sider's global gamepad-to-keyboard mapping is not applied to it. Actual physical button names can vary. Test keyboard as a fallback.
