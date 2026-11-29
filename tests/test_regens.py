"""Portable Sider event-contract simulation; not an FL27 integration test.
Install lupa (Python Lua runtime), then run: python tests/test_regens.py
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from lupa.luajit21 import LuaRuntime

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / 'modules/regens.lua').read_text(encoding='utf-8')

def setup(root):
    lua = LuaRuntime(unpack_returned_tuples=True)
    lua.globals().root_path = str(root) + '/'
    lua.execute(r'''
        local original_open = io.open
        io.open = function(path, mode) return original_open(path:gsub('\\', '/'), mode) end
        tick = 100
        os.time = function() return tick end
        messages = {}
        log = function(s) messages[#messages+1] = s end
        events = {}
        ctx = { sider_dir = root_path, register = function(name, fn) events[name] = fn end }
    ''')
    mod = lua.execute(SOURCE)
    mod.init(lua.globals().ctx)
    return lua, mod, lua.globals().ctx

def text(mod, ctx):
    return mod.overlay_on(ctx)[0]

def run():
    lua, mod, ctx = setup(ROOT)
    intro_text, intro_image, _ = mod.overlay_on(ctx)
    assert 'THE GAME REMEMBERS' in intro_text and intro_image.endswith('intro\\001.png')
    assert lua.globals().events['gamepad_input'] is not None
    mod.key_down(ctx, 0x20)  # Intro skip does not navigate.
    assert 'Bellingham' in text(mod, ctx)
    assert mod.overlay_on(ctx)[1].endswith('cards\\bellingham_zidane.png')
    mod.key_down(ctx, 0x27)
    assert 'Yamal' in text(mod, ctx)
    assert mod.overlay_on(ctx)[1].endswith('cards\\yamal_messi.png')
    mod.key_down(ctx, 0x0d)
    assert 'STYLE COMPARISON' in text(mod, ctx)
    mod.key_down(ctx, 0x08)
    assert 'STYLE COMPARISON' not in text(mod, ctx)
    mod.gamepad_input(ctx, lua.table_from({'DPAD': 8}))
    assert 'Mbappe' in text(mod, ctx)
    mod.gamepad_input(ctx, lua.table_from({'DPAD': 8}))  # repeat is not another press
    assert 'Mbappe' in text(mod, ctx)
    mod.gamepad_input(ctx, lua.table_from({'DPAD': 0}))
    mod.gamepad_input(ctx, lua.table_from({'A': 1}))
    assert 'STYLE COMPARISON' in text(mod, ctx)
    mod.gamepad_input(ctx, lua.table_from({'B': 1}))
    assert 'STYLE COMPARISON' not in text(mod, ctx)
    for _ in range(11): mod.key_down(ctx, 0x27)
    assert 'Mbappe' in text(mod, ctx)
    lua2, mod2, ctx2 = setup(ROOT)
    text(mod2, ctx2)
    lua2.globals().tick = 107
    assert 'Bellingham' in text(mod2, ctx2)
    lua3, mod3, ctx3 = setup(ROOT)
    text(mod3, ctx3)
    mod3.gamepad_input(ctx3, lua3.table_from({'X': 1}))
    assert 'Bellingham' in text(mod3, ctx3)
    with TemporaryDirectory() as d:
        _, missing, ctx4 = setup(d)
        assert 'No valid pairs' in text(missing, ctx4)
    with TemporaryDirectory() as d:
        content = Path(d) / 'content' / 'regens'
        (content / 'cards').mkdir(parents=True)
        (content / 'cards' / 'placeholder.png').write_bytes(b'placeholder')
        (content / 'pairs.txt').write_text('intro_seconds=0\npair=One|Two|missing.png|why|one profile|two profile\n', encoding='utf-8')
        _, fallback, ctx5 = setup(d)
        assert fallback.overlay_on(ctx5)[1].endswith('cards\\placeholder.png')
        assert 'One' in text(fallback, ctx5)
    print('PASS: Sider callback simulation, intro timing/skip, images, navigation, details, controller and fallbacks')

if __name__ == '__main__': run()
