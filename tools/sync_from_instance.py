# TerraFormaRoma, by Travelboy22.
# Copies the pack's own files from the ATLauncher instance into this repo's pack/ folder, so they are
# versioned: KubeJS scripts and data, FTB Quests files, the configs the pack changes, the anvil helper resource
# pack, the shader packs' default settings (the shader zips themselves come from Modrinth), and the few
# options.txt defaults the pack sets.
# Usage: python -I tools/sync_from_instance.py <instance dir>
import glob, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(os.path.dirname(HERE), 'pack')
PATHS = [
    'kubejs/startup_scripts', 'kubejs/server_scripts', 'kubejs/client_scripts', 'kubejs/data', 'kubejs/assets',
    'kubejs/README-terraforma.md',
    'config/ftbquests/quests',
    'config/fml.toml', 'config/create-server.toml', 'config/tfc-server.toml', 'config/modernfix-mixins.properties',
    'config/coldsweat/main.toml',
    'config/DistantHorizons.toml', 'config/iris.properties', 'config/emi.css', 'config/sodium-extra-options.json',
    'config/fpsreducer/fpsreducer-client.toml',
    'config/tombstone-common.toml', 'config/tombstone-server.toml', 'config/firmacivport-server.toml',
    'config/fallingtrees/common.json', 'config/fallingtrees/client.json',
    # 2026-12-10 wishlist: small mobs only for Carry On, Ultimine 8 blocks, window title, Xaero radar colours and clock
    'config/fowlplay.json5', 'config/carryon-common.toml', 'config/ftbultimine-server.snbt', 'config/customwindowtitle-client.toml',
    'config/sophisticatedbackpacks-server.toml', 'config/createhorsepower-server.toml',
    'config/xaero/minimap/default_radar_categories_client.json',
    'config/xaero/minimap/profiles/info_display_config/default.cfg.txt',
    'config/emixx',   # EMI++ stack groups: each item family in all woods, rocks or metals folded into one entry
    'resourcepacks', 'patchouli_books',
]
GLOBS = ['shaderpacks/*.txt']
# options.txt keys the pack sets (plus every keybind, see tools/keybind_defaults.py); Minecraft fills in the rest.
OPTION_KEYS = ['renderDistance', 'simulationDistance', 'resourcePacks', 'incompatibleResourcePacks',
               # performance defaults (2026-12-06 optimisation run)
               'enableVsync', 'maxFps', 'entityShadows', 'biomeBlendRadius', 'particles']

inst = sys.argv[1]
if os.path.exists(DEST):
    shutil.rmtree(DEST)
n = 0
for p in PATHS:
    src = os.path.join(inst, p)
    dst = os.path.join(DEST, p)
    if os.path.isdir(src):
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns('example_*'))
        n += sum(len(f) for _, _, f in os.walk(dst))
    elif os.path.isfile(src):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        n += 1
for g in GLOBS:
    for src in glob.glob(os.path.join(inst, g)):
        dst = os.path.join(DEST, os.path.relpath(src, inst))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        n += 1
opts = os.path.join(inst, 'options.txt')
if os.path.isfile(opts):
    with open(opts, encoding='utf-8') as f:
        keep = [l for l in f.read().splitlines() if l.split(':', 1)[0] in OPTION_KEYS or l.startswith('key_')]
    with open(os.path.join(DEST, 'options.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(keep) + '\n')
    n += 1
print(f'{n} files copied to {DEST}')
