# TerraFormaRoma, by Travelboy22.
# The pack's default keybinds: every key a player needs in the world has its own key, and keys that only clash or
# that players rarely use are unbound (they can still be set under Options > Controls). Menu-only keys (JEI, FTB
# Quests' editor, Create's modifier keys) may share keys, since they only work inside their own screens.
# Usage: python -I tools/keybind_defaults.py <instance dir>   (run while the game is closed; it rewrites options.txt)
import os, re, sys

NONE = 'key.keyboard.unknown'
DEFAULTS = {
    # Important, and each on a key of its own
    'iris.keybind.toggleShaders': 'key.keyboard.k',           # shaders on/off
    'iris.keybind.shaderPackSelection': 'key.keyboard.o',     # shader pack menu
    'tfcgenviewer.key.open_viewer': 'key.keyboard.j',         # TFC world generation viewer (was K)
    'key.sophisticatedbackpacks.open_backpack': 'key.keyboard.b',
    'key.toms_storage.open_terminal': 'key.keyboard.n',       # wireless terminal (was B)
    'gui.xaero_open_map': 'key.keyboard.m',
    'tfc.key.cycle_chisel_mode': 'key.keyboard.h',            # was M, under the world map
    'key.viaequina.auto_ride': 'key.keyboard.g',
    'key.viaequina.slower_gait': 'key.keyboard.z',
    'key.viaequina.faster_gait': 'key.keyboard.x',
    'key.astikorcartsredux.action': 'key.keyboard.r',
    # Unbound: clashed with the keys above, or rarely needed
    'key.kubejs.kubedex': NONE,                               # was K
    'gui.xaero_new_waypoint': NONE,                           # was B; keypad + (instant waypoint) and U remain
    'key.curios.open.desc': NONE,                             # was G; the inventory has a Curios button
    'iris.keybind.reload': NONE,                              # was R; for shader developers
    'key.createrailwaysnavigator.route_overlay_options': NONE,  # was R
    'key.astikorcartsredux.slow': NONE,                       # was Z
    'gui.xaero_enlarge_map': NONE,                            # was Z
    'key.saveToolbarActivator': NONE,                         # was C; creative hotbars
    'key.loadToolbarActivator': NONE,                         # was X; creative hotbars
    'key.ftbfiltersystem.get_or_filter_hotbar': NONE,
    'key.ftbfiltersystem.get_or_filter_inv': NONE,
    'fpsreducer.key.openGui': NONE,
    'fpsreducer.key.forceIdle': NONE,
    'framedblocks.key.update_cull': NONE,
    'key.jade.show_overlay': NONE,
    'key.jade.toggle_liquid': NONE,
    'key.jade.show_recipes': NONE,
    'key.jade.show_uses': NONE,
    'key.jade.narrate': NONE,
    # FTB Chunks (2026-12-10): its own maps are off (Xaero's are the pack's maps), so only the claim manager keeps a key
    'key.ftbchunks.claim_manager': 'key.keyboard.semicolon',
    'key.ftbchunks.map': NONE,                                # was M, Xaero's world map
    'key.ftbchunks.add_waypoint': NONE,
    'key.ftbchunks.waypoint_manager': NONE,
    'key.ftbchunks.toggle_minimap': NONE,
    'key.ftbchunks.minimap.zoomIn': NONE,
    'key.ftbchunks.minimap.zoomOut': NONE,
    # Simple Voice Chat: push to talk stays on Caps Lock; its menu (groups, settings, volumes) on apostrophe
    'key.voice_chat': 'key.keyboard.apostrophe',              # was V, TFC's place-block key
    'key.mute_microphone': NONE,                              # was M
    'key.disable_voice_chat': NONE,                           # was N
    'key.hide_icons': NONE,                                   # was H
    'key.voice_chat_group': NONE,                             # was G
}

if __name__ == '__main__':
    path = os.path.join(sys.argv[1], 'options.txt')
    with open(path, encoding='utf-8') as f:
        text = f.read()
    missing = []
    for name, key in DEFAULTS.items():
        text, n = re.subn(r'^key_' + re.escape(name) + r':.*$', f'key_{name}:{key}', text, flags=re.M)
        if not n:                  # a mod added since the last save: options.txt has no line for it yet
            text = text.rstrip('\n') + f'\nkey_{name}:{key}\n'
            missing.append(name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'{len(DEFAULTS)} keybinds set' + (f'; added (new to options.txt): {missing}' if missing else ''))
