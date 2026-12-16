# TerraFormaRoma, by Travelboy22.
# Writes MODS.md: every mod in the pack with its authors, license and links (Modrinth and CurseForge).
# Inputs (made while preparing a release, kept in docs/release/):
#   modlist.json  [{file, name, version, slug, mr_id}]   from the ATLauncher instance
#   mr_info.json  {mr_id: {title, slug, license, authors}} from Modrinth's public API
#   cf_ids.json   [{file, cf_slug, project_id, file_id, match}] looked up on curseforge.com
# Usage: python -I tools/credits.py
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REL = os.path.join(ROOT, 'docs', 'release')

# Mods not on Modrinth, or Travelboy22's own: listed by hand.
EXTRA = {
    'ftb-library': ('FTB Library', 'FTB Team', 'LGPL-2.1', 'https://www.curseforge.com/minecraft/mc-mods/ftb-library-forge'),
    'ftb-teams': ('FTB Teams', 'FTB Team', 'LGPL-2.1', 'https://www.curseforge.com/minecraft/mc-mods/ftb-teams-forge'),
    'ftb-quests': ('FTB Quests', 'FTB Team', 'LGPL-2.1', 'https://www.curseforge.com/minecraft/mc-mods/ftb-quests-forge'),
    'ftb-filter-system': ('FTB Filter System', 'FTB Team', 'LGPL-2.1', 'https://www.curseforge.com/minecraft/mc-mods/ftb-filter-system'),
    'ftb-xmod-compat': ('FTB XMod Compat', 'FTB Team', 'LGPL-2.1', 'https://www.curseforge.com/minecraft/mc-mods/ftb-xmod-compat'),
    'ftb-chunks': ('FTB Chunks', 'FTB Team', 'All Rights Reserved', 'https://www.curseforge.com/minecraft/mc-mods/ftb-chunks-forge'),
    'ftb-ultimine': ('FTB Ultimine', 'FTB Team', 'All Rights Reserved', 'https://www.curseforge.com/minecraft/mc-mods/ftb-ultimine-forge'),
    'creepycrawliesport': ('TFC: Creepy-crawlies (Unofficial Port)', 'RTCornejo (original), Travelboy22 (this port)', 'MIT', ''),
    'handsontfcfishing': ('Hands-On TFC Fishing', 'Travelboy22; based on Hands-On Fishing by Pocky', 'MIT', ''),
    'handsonterrafirmacraft': ('Hands-On TerraFirmaCraft', 'Travelboy22; a fork of Hands-On Fishing by Pocky', 'MIT', ''),
    "sacks 'n such": ("Sacks 'N Such (Community NeoForge Port)", 'Traister101 (original), syntaxHighlight (this port)', 'MIT', 'https://www.curseforge.com/projects/1666340'),
    'firmapost': ('Firma Post', 'Travelboy22; a fork of Mighty Mail by MrCrayfish', 'MIT', ''),
    'diegesis': ('Diegesis', 'Pocky', 'MIT', 'https://www.curseforge.com/minecraft/mc-mods/diegesis'),
    'firmacivport': ('Firma: Civilization (Unofficial Port)', "alekiponi (original, with Traister101 and EERussianGuy), izharus (first 1.21.1 port), Travelboy22 (this port); bundles aleki's Nifty Ships by alekiponi", 'MIT', ''),
    'tfcimmersiveportals': ('TFC Immersive Portals', 'qouteall and iPortalTeam (Immersive Portals), Travelboy22 (this fork for TerraFormaRoma)', 'Apache-2.0', ''),
    'rnr-concrete-flow': ('RNR Concrete Flow', 'Atfaster', 'MIT', 'https://www.curseforge.com/minecraft/mc-mods/rnr-concrete-flow'),
    'tfcorewashing': ('TFC Ore Washing', 'sirRobson', 'AFL-3.0', 'https://www.curseforge.com/minecraft/mc-mods/tfc-ore-washing'),
    'tfc_debark': ('TFC Debark', 'see CurseForge', 'see CurseForge', 'https://www.curseforge.com/minecraft/mc-mods/tfc-debark'),
}
OWN = {
    'CreateMillrace': 'Create: Millrace', 'CreateGradus': 'Create: Gradus', 'CreateAquaeductus': 'Create: Aquaeductus',
    'TravelersRailways': 'Traveler\'s Railways', 'TomsCreativeCrafting': "Tom's Creative Crafting",
    'TomsApplicableEnergies': "Tom's Applicable Energies",
    'TerraNatalis': 'Terra Natalis', 'GenViewerMarker': 'GenViewer Marker', 'GenViewerSeasons': 'GenViewer Seasons', 'FirmaVeins': 'Firma Veins for EMI',
    'FirmaFulcra': 'Firma Fulcra', 'FirmaNets': 'Firma Nets', 'FirmaSalting': 'Firma Salting', 'FirmaFins': 'Firma Fins', 'TemperatureTrend': 'Temperature Trend', 'FirmaMedica': 'Firma Medica', 'E4mcKryptonCompat': 'e4mc Krypton Compat', 'PortaAmicorum': 'Porta Amicorum', 'ArborDynamica': 'Arbor Dynamica',
}


def load(name, default):
    p = os.path.join(REL, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


def main():
    mods = load('modlist.json', [])
    info = load('mr_info.json', {})
    cf = {c['file']: c for c in load('cf_ids.json', [])}
    own, rows = [], []
    for m in mods:
        f = m['file']
        key = next((k for k in OWN if f.startswith(k)), None)
        if key:
            own.append((OWN[key], f))
            continue
        c = cf.get(f, {})
        cf_link = (f"[CurseForge](https://www.curseforge.com/minecraft/mc-mods/{c['cf_slug']})"
                   if c.get('cf_slug') and c.get('project_id') else '')
        i = info.get(m.get('mr_id') or '')
        if i:
            name, authors, lic = i['title'], ', '.join(i['authors']) or 'see project page', i['license'] or '?'
            links = f"[Modrinth](https://modrinth.com/mod/{i['slug']})" + (' / ' + cf_link if cf_link else '')
        else:
            e = next((v for k, v in EXTRA.items() if f.lower().startswith(k)), None)
            if not e:
                name, authors, lic, links = f, '?', '?', cf_link
            else:
                name, authors, lic = e[0], e[1], e[2]
                links = cf_link or (f'[CurseForge]({e[3]})' if e[3] else 'not on CurseForge yet')
        rows.append((name.strip(), authors, lic, links, f))
    rows.sort(key=lambda r: r[0].lower())
    out = ['# Mods in TerraFormaRoma', '',
           'Every mod keeps its own license and belongs to its authors. Thank you to all of them. The pack only',
           'configures them and adds recipes, quests and scripts of its own.', '',
           "## Travelboy22's own mods", '']
    out += [f'- **{n}** (`{f}`)' for n, f in sorted(own)]
    out += ['', '## Everyone else\'s mods', '', '| Mod | Authors | License | Links |', '|---|---|---|---|']
    out += [f'| {n} | {a} | {l} | {k} |' for n, a, l, k, _ in rows]
    out += ['', '## Shader packs and resource packs', '',
            '- **Visual Vibrance** by jbritain (the default shader pack). Its license allows it in free packs only.',
            '- **Complementary Shaders: Reimagined** and **Unbound** by EminGT (Complementary Development).',
            '- **MakeUp: Ultra Fast** by XorDev.',
            '- **Perfected Anvil Helper** by Vizzy, based on Simon\'s TFC Anvil GUI (CC BY 4.0). The pack format was',
            '  updated for 1.21.1; the texture is unchanged.', '']
    open(os.path.join(ROOT, 'MODS.md'), 'w', encoding='utf-8').write('\n'.join(out))
    print(f'MODS.md: {len(own)} own mods, {len(rows)} others')


if __name__ == '__main__':
    main()
