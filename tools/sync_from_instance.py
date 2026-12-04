# TerraFormaRoma, by Travelboy22.
# Copies the pack's own files from the ATLauncher instance into this repo's pack/ folder, so they are
# versioned: KubeJS scripts and data, FTB Quests files, and the configs the pack changes.
# Usage: python -I tools/sync_from_instance.py <instance dir>
import os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(os.path.dirname(HERE), 'pack')
PATHS = [
    'kubejs/startup_scripts', 'kubejs/server_scripts', 'kubejs/client_scripts', 'kubejs/data', 'kubejs/assets',
    'kubejs/README-terraforma.md',
    'config/ftbquests/quests',
    'config/fml.toml', 'config/create-server.toml', 'config/tfc-server.toml', 'config/modernfix-mixins.properties',
    'config/coldsweat/main.toml',
]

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
print(f'{n} files copied to {DEST}')
