# TerraFormaRoma, by Travelboy22.
# Fills docs/release/own_ids.json with the CurseForge file of each of Travelboy22's own mods that matches the exact jar
# in the instance. CurseForge shows our uploads under their jar name (e.g. FirmaNets-1.8.1-neoforge-1.21.1.jar), so a
# jar only counts when its name is there. Mods whose current version isn't on CurseForge stay bundled.
# Reads public project pages through api.cfwidget.com (no API key; only the public project id is sent).
#   python -I tools/own_cf_ids.py <instance>
import json, os, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REL = os.path.join(os.path.dirname(HERE), 'docs', 'release')
# Jar name prefix -> CurseForge project id (from each mod's publish workflow).
PROJECTS = {
    'E4mcKryptonCompat': 1873652, 'TemperatureTrend': 1873650, 'CreepyCrawliesPort': 1873645,
    'FirmaMedica': 1873641, 'FirmaPost': 1873637, 'FirmaFins': 1873635, 'FirmaSalting': 1873628,
    'FirmaNets': 1873615, 'HandsOnTFCFishing': 1873608, 'HandsOnTerraFirmaCraft': 1873601,
    'TravelersRailways': 1855107, 'TomsCreativeCrafting': 1855084, 'TomsApplicableEnergies': 1855078,
    'TerraNatalis': 1855112, 'GenViewerMarker': 1855093, 'FirmaVeins': 1860142, 'FirmaFulcra': 1860116,
    'FirmaCivPort': 1860146, 'CreateMillrace': 1855050, 'CreateGradus': 1855062, 'CreateAquaeductus': 1855029,
}


def files(project):
    req = urllib.request.Request(f'https://api.cfwidget.com/{project}',
                                 headers={'User-Agent': 'TerraFormaRoma-pack-tool/1.0'})
    for _ in range(5):
        d = json.load(urllib.request.urlopen(req, timeout=60))
        if d.get('files') is not None:
            return d['files']
        time.sleep(5)   # cfwidget answers "queued" for a page it hasn't cached yet
    return []


def main(inst):
    path = os.path.join(REL, 'own_ids.json')
    own = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    jars = sorted(f for f in os.listdir(os.path.join(inst, 'mods')) if f.endswith('.jar'))
    for prefix, project in PROJECTS.items():
        jar = next((j for j in jars if j.startswith(prefix)), None)
        if not jar:
            continue
        match = next((f for f in files(project) if f.get('display') == jar or f.get('name') == jar), None)
        if match:
            own[jar] = {'project_id': project, 'file_id': match['id'], 'cf_name': match['name']}
            print(f'{jar}: CurseForge file {match["id"]}')
        else:
            own.pop(jar, None)
            print(f'{jar}: not on CurseForge yet (stays bundled)')
    # drop entries for jars no longer in the pack
    own = {k: v for k, v in own.items() if k in jars}
    json.dump(own, open(path, 'w', encoding='utf-8', newline='\n'), indent=1, sort_keys=True)


if __name__ == '__main__':
    main(sys.argv[1])
