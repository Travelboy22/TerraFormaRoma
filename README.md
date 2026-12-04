# TerraFormaRoma

A TerraFirmaCraft modpack for Minecraft 1.21.1 (NeoForge) by Travelboy22.

TerraFirmaCraft survival with a Roman endgame: farming, aqueducts, mills, preserved food, wine and aged
drinks, Create machinery turned by horses, water and steam, and Create trains carrying goods across the
province. The capstone is the **Horreum**, a Tom's Simple Storage warehouse fed by rail, with slow
auto-crafting through Create's stock network (the *officina*).

The pack's design was inspired by TerraFirmaGreg-Modern (LGPL-3.0). All scripts and quest text here are
written fresh for KubeJS 7 and FTB Quests 2101.

## Layout

```
docs/          design (phase1, phase2), build-status.md (progress log), crash evidence
tools/         questgen.py (quest outlines -> FTB Quests files), questcheck.py (item/tag checker),
               quern2create.py (TFC quern -> Create milling/crushing recipes), sync_from_instance.py
tools/quests/  one Python outline per quest chapter
pack/          copy of the pack's own files from the ATLauncher instance (KubeJS, quests, changed configs)
```

## Working on it

The live instance is `D:\atlauncher\instances\TerraFormaRoma`.

1. Edit `tools/quests/*.py`.
2. Run `python -I tools/questcheck.py <instance>`, then `python -I tools/questgen.py <instance>`.
3. Test in game.
4. Run `python -I tools/sync_from_instance.py <instance>` and commit.

## Mods

About 103 mods (`docs/mods.txt` lists the jars). Almost all come from Modrinth. The FTB mods (Library, Teams,
Quests, Filter System, XMod Compat) and TFC Debark come from CurseForge. See `docs/phase2-design.md` and `docs/build-status.md` for the full list and
the reasons for each choice.
