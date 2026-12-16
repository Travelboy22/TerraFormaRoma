# TerraFormaRoma, by Travelboy22.
# Builds the CurseForge modpack zip: manifest.json (mods, shader and resource packs referenced by CurseForge
# project and file id, never bundled), modlist.html, and overrides/ with the pack's own files.
#   docs/release/cf_ids.json   [{file, project_id, file_id, match}]  third-party files, looked up on curseforge.com
#   docs/release/own_ids.json  {"<jar file name>": {"project_id": n, "file_id": n}}  Travelboy22's mods once
#                              uploaded to CurseForge; until then --draft puts their jars in overrides/mods.
# Usage: python -I tools/cf_export.py <instance> <version> <output dir> [--draft]
import json, os, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REL = os.path.join(ROOT, 'docs', 'release')
OWN_PREFIXES = ('ArborDynamica', 'E4mcKryptonCompat', 'FirmaPost', 'FirmaMedica', 'TemperatureTrend', 'FirmaFins', 'FirmaSalting', 'CreateMillrace', 'CreateGradus', 'CreateAquaeductus', 'TravelersRailways', 'TomsCreativeCrafting', 'TomsApplicableEnergies',
                'TerraNatalis', 'GenViewerMarker', 'GenViewerSeasons', 'TFCImmersivePortals', 'PortaAmicorum', 'FirmaVeins', 'FirmaFulcra', 'FirmaNets',
                'FirmaCivPort', 'CreepyCrawliesPort', 'HandsOnTerraFirmaCraft', 'HandsOnTFCFishing')  # the ports: Travelboy22's MIT ports of alekiponi's Firma: Civilization and RTCornejo's TFC: Creepy-crawlies
LOADER = 'neoforge-21.1.265'
# Folders and files of the instance that make up the pack (everything else is the player's own).
OVERRIDE_DIRS = ['config', 'kubejs', 'defaultconfigs', 'patchouli_books']
SKIP = ('.bak', 'sodium-fingerprint.json', 'xaeropatreon.txt')
# Third-party files that are not on CurseForge for 1.21.1 NeoForge, bundled because their licenses allow it
# (credited in MODS.md and on the CurseForge page).
BUNDLE_LICENSED = {
    'steampowered-1.21.1-3.2.1.jar': 'Create: Steam Powered, GPL-3.0-or-later',
    'TFC-Ore-Tooltips-NeoForge-1.21.1-4.3.0.jar': 'TFC Ore Tooltips by Grimm147, MIT',
    'viaequina-1.0.0.jar': 'Via Equina by thebee03, CC0-1.0',
    'tomssimplestorageintfc-1.1.0.jar': 'Toms Simple Storage in TFC by Lepidocrocite, MIT',
}
# Our copy of the anvil helper has the 1.21.1 pack format; CurseForge's copy is the 1.20.1 file (CC BY 4.0).
BUNDLE_OK = {'resourcepacks/Perfected Anvil Helper.zip'}


def load(name, default):
    p = os.path.join(REL, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


def main(inst, version, out_dir, draft):
    cf = {c['file']: c for c in load('cf_ids.json', []) if c.get('project_id') and c.get('file_id')}
    own = load('own_ids.json', {})
    files, bundled, missing = [], [], []

    def ref(name):
        c = cf.get(name) or own.get(name)
        if c:
            files.append({'projectID': int(c['project_id']), 'fileID': int(c['file_id']), 'required': True})
            return True
        return False

    for f in sorted(os.listdir(os.path.join(inst, 'mods'))):
        if not f.endswith('.jar') or f.startswith('testbridge'):
            continue
        if ref(f):
            continue
        if f in BUNDLE_LICENSED:
            bundled.append(('mods/' + f, os.path.join(inst, 'mods', f)))
            continue
        if f.startswith(OWN_PREFIXES) and draft:
            bundled.append(('mods/' + f, os.path.join(inst, 'mods', f)))
        else:
            missing.append('mods/' + f)
    for folder in ('shaderpacks', 'resourcepacks'):
        d = os.path.join(inst, folder)
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            rel = f'{folder}/{f}'
            if f.endswith('.txt'):
                bundled.append((rel, os.path.join(d, f)))          # shader settings, ours
            elif rel in BUNDLE_OK:
                bundled.append((rel, os.path.join(d, f)))
            elif not (ref(rel) or ref(f)):
                missing.append(rel)
    if missing and not draft:
        raise SystemExit('not on CurseForge and not allowed in overrides:\n  ' + '\n  '.join(missing))

    for top in OVERRIDE_DIRS:
        base = os.path.join(inst, top)
        for dirpath, _, names in os.walk(base):
            for n in names:
                if n.endswith(SKIP):
                    continue
                full = os.path.join(dirpath, n)
                bundled.append((os.path.relpath(full, inst).replace(os.sep, '/'), full))
    bundled.append(('options.txt', os.path.join(ROOT, 'pack', 'options.txt')))  # the pack's defaults only
    # Shader on/off is the pack's default, not whatever the developer's own instance last had
    bundled = [(r, f) for r, f in bundled if r != 'config/iris.properties']
    bundled.append(('config/iris.properties', os.path.join(ROOT, 'pack', 'config', 'iris.properties')))

    manifest = {
        'minecraft': {'version': '1.21.1', 'modLoaders': [{'id': LOADER, 'primary': True}], 'recommendedRam': 8192},
        'manifestType': 'minecraftModpack', 'manifestVersion': 1,
        'name': 'TerraFormaRoma', 'version': version, 'author': 'Travelboy22',
        'files': files, 'overrides': 'overrides',
    }
    os.makedirs(out_dir, exist_ok=True)
    name = f'TerraFormaRoma-{version}' + ('-DRAFT' if draft else '') + '.zip'
    path = os.path.join(out_dir, name)
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('manifest.json', json.dumps(manifest, indent=2))
        z.writestr('modlist.html', '<ul>\n' + ''.join(
            f'<li>CurseForge project {x["projectID"]}, file {x["fileID"]}</li>\n' for x in files) + '</ul>\n')
        for rel, full in bundled:
            z.write(full, 'overrides/' + rel)
    print(f'{path}\n  {len(files)} references, {len(bundled)} override files'
          + (f'\n  not included (need CurseForge ids or an upload first): {missing}' if missing else '')
          + (f'\n  own mods bundled in overrides (draft only): '
             f'{[r for r, _ in bundled if r.startswith("mods/")]}' if draft else ''))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], '--draft' in sys.argv)
