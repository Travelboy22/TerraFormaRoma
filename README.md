# TerraFormaRoma

**A TerraFirmaCraft modpack for Minecraft 1.21.1 (NeoForge), by Travelboy22.**

From a handful of flint to a Roman province. TerraFormaRoma is TerraFirmaCraft survival with Create and a
Roman theme: you knap stone, smelt and work metal by hand, farm through real seasons, raise water with Roman
machines, turn mills with horses and rivers, run trains between your stations, and end by founding a
**Horreum**: a great warehouse your trains keep full and your workshops keep stocked.

- **Field guide:** [Liber Coloni](https://travelboy22.github.io/TerraFormaRoma/), also in game (every player gets
  the book on first join).
- **Download:** on CurseForge (search for TerraFormaRoma).

## What makes it different

- **No machines for their own sake.** No electricity, no voltage tiers, no space. Machines are few, visible
  and slow; what grows is your logistics: water, roads, carts, trains and storage.
- **Progress is measured in anvils**, as the Romans measured it in metal: copper, bronze, wrought iron,
  steel and black steel.
- **Create, rebuilt on TFC metal.** Create starts in the Iron Age, runs on TFC sheets and ingots, and is
  powered by horses, water wheels, windmills and finally steam.
- **Food is an economy.** Farming, cheese and wine in the cellar, Roman cooking (Caupona), aged drinks. Food
  keeps rotting even inside packages on a train.
- **Made for this pack:** ten of Travelboy22's own mods (below), an unofficial 1.21.1 port of
  Firma: Civilization, and Liber Coloni, the pack's own field guide.
- **Good looking out of the box:** Distant Horizons and four tuned shader packs, the default (Visual
  Vibrance) with blocky, pixel-aligned shadows that fit Minecraft.

## The ages

The quest book (FTB Quests, 458 quests) follows the ages. Each one opens with a new anvil.

| Chapter | Age | What happens |
|---|---|---|
| Ave, Colonus! | Start | How the pack works, the two field guides, teams |
| Aetas Lapidea | Stone Age | Knapping, fire, pottery, native copper, the copper anvil |
| Aes | Bronze Age | Bronze, the quern and bread, barrels and brewing, carts, roads, roofs |
| Ferrum | Iron Age | The bloomery and wrought iron; Create on horse and water power; Via Romana |
| Ingenium | Roman engineering | Steel, aqueducts and pumps, windmills, brass, the mechanical crafter |
| Vapor | Steam and rail | Black steel, steam engines, Create trains, packages and the stock network |
| Horreum | The capstone | The Imperial Charter, Tom's storage fed by rail, crafting to order: *Provincia* |
| Agricultura, Popina | The province | Farming, husbandry, cellars, cheese, wine, Roman cooking and baths |
| Infernum | The underworld | Volcanic obsidian, the portal (or Beneath's sacrifice), surviving the Nether, cursecoal and the Hellforge, soul farming, altars and tomes |
| Opera | Mod chapters | Create: Millrace, Create: Gradus, Create: Aquaeductus, Traveler's Railways, Sophisticated Backpacks |
| Consilia | Tips | Sleep, clothing, maps, looking things up |

## Travelboy22's own mods

| Mod | What it adds |
|---|---|
| Create: Millrace | Water wheels of 7, 9 and 11 blocks, and a bearing that turns a wheel you build yourself |
| Create: Gradus | Tiered transmission: bronze, wrought iron, steel and black steel shafts and cogs with speed and load limits |
| Create: Aquaeductus | Roman water lifting: noria, Archimedes screw, chain pump and bucket chain feeding TFC's aqueducts |
| Traveler's Railways | Stations, timetables, junctions, semaphore signals and steam trains on ordinary minecart track |
| Tom's Creative Crafting | Order items at a Tom's storage terminal and let Create's factory gauges craft them |
| Tom's Applicable Energies | A Pattern Provider for Tom's storage: write recipes into it, face it at a machine, and order from the terminal |
| Terra Natalis | Choose the climate you start in (Latium, Aethiopia, Aegyptus, Germania, Thule) |
| GenViewer Marker | Your position and facing on TFC GenViewer's world map (J) |
| Firma Veins for EMI | Every TFC ore vein in EMI: grades, host rocks, depth, rarity and where it forms (R on any ore) |
| Firma Fulcra | Stronger mine supports for every age: timber frames, masonry columns and arches, iron girders, steel trusses and poured Roman concrete |

Also ported for this pack: **Firma: Civilization (Unofficial 1.21.1 Port)**, alekiponi's dugout canoes, kayaks,
rowboats, sloops, cannons and navigation instruments (original by alekiponi, first 1.21.1 port by izharus, MIT).

The full mod list, with every author, license and link, is in [MODS.md](MODS.md).

## Installing

**VR:** the pack includes [Vivecraft](https://modrinth.com/mod/vivecraft) (with ViveCraft Compat), **switched off by
default**: without a headset nothing changes. With a SteamVR headset connected, turn VR on in Vivecraft's VR settings.
A server needs Vivecraft too for full VR features (e.g. other players seeing your arms). Shaders and Distant Horizons
are heavy in VR: turn them off if it stutters.

**CurseForge app:** search for TerraFormaRoma and install. Give Minecraft at least 8 GB of memory.

**Other launchers (Prism, ATLauncher, MultiMC):** import the CurseForge zip from the CurseForge page; they
read CurseForge modpack zips directly.

**Servers:** use the same mods. Client-only mods (shaders, Iris, Sodium, the minimap, GenViewer Marker and the
like) can stay out of a server. Keep Distant Horizons on the server: it then sends players the distant terrain
so they needn't explore it first.

## Building the pack from this repository

The repository holds everything that is the pack's own; mods come from Modrinth and CurseForge.

```
pack/            the pack's files as they go into an instance: KubeJS scripts and data, FTB quests,
                 changed configs, the Liber Coloni book (patchouli_books/), options and shader settings
tools/           generators and helpers (Python 3, standard library only)
  quests/        one outline per quest chapter -> questgen.py writes the FTB Quests files
  fieldguide/    one module per Liber Coloni category -> fieldguide.py (book), fieldguide_site.py (website)
  keybind_defaults.py, credits.py, sync_from_instance.py, quern2create.py, ...
site/            the field guide website, built by tools/fieldguide_site.py and published by GitHub Pages
docs/            design notes, build-status.md (a detailed log of every change and test), release data
MODS.md          every mod with credits and links
```

To work on it, set up an instance with the mods in [MODS.md](MODS.md) (or install the released pack), copy
`pack/` into it, then:

1. Edit `tools/quests/*.py` or `tools/fieldguide/*.py`.
2. Run `python -I tools/questgen.py <instance>`, `python -I tools/fieldguide.py <instance>` and
   `python -I tools/fieldguide_site.py <instance>`.
3. Test in game.
4. Run `python -I tools/sync_from_instance.py <instance>` to copy the instance's pack files back into `pack/`,
   and commit.

## Credits

TerraFormaRoma is made by **Travelboy22**. The mods belong to their authors; see [MODS.md](MODS.md). The
pack's layout was inspired by TerraFirmaGreg-Modern (LGPL-3.0); all scripts and quest text here are written
fresh. Thank you to the TerraFirmaCraft team and everyone who makes mods for it.

## License

The pack's own files in this repository (scripts, quests, configs, the field guide and the tools) are under the
[MIT License](LICENSE). The mods, shader packs and resource packs it uses keep their own licenses.
