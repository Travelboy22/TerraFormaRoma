# TerraFormaRoma: build status

Instance: `D:\atlauncher\instances\TerraFormaRoma` ("TerraFormaRoma"), managed by the atlauncher-modpack MCP.
Minecraft 1.21.1, NeoForge 21.1.265, 8 GB, Java arg `-Djava.util.Arrays.useLegacyMergeSort=true` (fixes an EMI
recipe-sorting crash). Author: Travelboy22.

## 2026-12-02: phase 3, step 1

**Mods:** 78 jars from Modrinth, installed in three groups. `atl_check` is clean, and each group passed a
test launch (title screen → world).
- TFC group: TFC 4.2.16, Firmalife 3.0.16, AFC, Beneath, RnR (+ BlockRunner), Aged Alcohol, Astikor Carts
  (+ Redux), Hot or Not, Canes, Weld Button, Vessel Tooltip, Support Indicator, GenViewer, Tumbleweed, Ruins,
  Water Flasks, Barrels 2012, TFC Cold Sweat (+ Cold Sweat), FirmaNutrition, TerraFirmaThings, Regrowing
  Forests, Farmer's Delight TFC.
- Create group: Create 6.0.10, Horse Power, Steam Powered, Connected, Deco, Copycats+, Threaded Trains,
  Railways Navigator (+ DragonLib), Factory Logistics, Steam 'n' Rails NeoForge 0.2.1, Via Romana,
  FramedBlocks, JEI.
- Storage, UI and performance: Tom's Simple Storage 2.4.2, Toms Simple Storage in TFC, Create Contraption
  Terminals, KubeJS 7 + TFC + Create + LootJS, EMI + EMI Loot, Jade, Patchouli, Sophisticated Backpacks,
  Carry On, Comforts, Xaero's maps, ModernFix, FerriteCore, Sodium, ImmediatelyFast, Entity Culling,
  Immersive Optimization, Krypton Reno, Particle Core, FPS Reducer, Chunky.

**Capstone test, passed:** chests → Tom's `inventory_connector` → `inventory_interface` → `create:packager`.
A redstone pulse packed items from both chests into one package. Create's stock network can therefore read a
Tom's network, so factory-gauge auto-crafting on the Horreum works without a custom mod. Packages also keep
the TFC food creation date, so food decay carries through.

**KubeJS:**
- Layout: `startup_scripts/main.js`, `startup_scripts/terraforma/constants.js`, `server_scripts/main.js`
  (dispatcher), `server_scripts/toms_storage/recipes.js`.
- New item `terraforma:imperial_charter`, made from wine, gouda, black steel, a Create package and paper.
- The `toms_storage:inventory_connector` recipe now needs the Charter. Verified in game.
- Datapack overrides disable Regrowing Forests recipes for Dynamic Trees TFC (not installed) and for the
  cacao and fig fruit trees.

**Known harmless log errors** (upstream data bugs, not ours):
- Farmer's Delight pie crust, Create Deco placard, TFCThings fire sling ammo.
- Factory Logistics Mekanism gauge, and the JEMI "chemical" ingredient type.
- TFC food data for Create Crafts & Additions cakes.
- Field-guide recipe links for cheese and barley bread.

## 2026-12-02: FTB mods added (83 mods)

- **FTB mods:** Library 2101.1.40, Teams 2101.1.12, Quests 2101.1.39, Filter System 21.1.5 and XMod Compat
  21.1.14.
  - The file ids were looked up on curseforge.com in the built-in browser. The jars were downloaded from
    CurseForge's CDN (mediafilez.forgecdn.net) and added with `atl_add_files`.
  - Their SHA-1 checksums match FTB's Maven exactly.
- **Architectury API 13.0.12 added from Modrinth.** Some mod bundles Architectury 13.0.6, but the FTB mods
  need 13.0.11 or newer. Without it, startup crashed with "requires architectury 13.0.11".
- **Test run:** title screen → world loads, no new errors.

## 2026-12-02: Create rebuilt on TFC metal (first pass)

**CurseForge check:** FirmaCiv, Sacks 'N Such and TFC Lunch Box have no 1.21.1 files there either, so they stay
out.

**`server_scripts/create/tags.js`:**
- Every TFC sheet counts as the matching `c:plates/<metal>`; iron = wrought iron (ingot, sheet, block).
- `c:plates/obsidian` = black steel sheet, so the railway casing (trains, stations, controls) needs black steel.
- Steam Powered's bronze tags accept all three TFC bronzes.

**`server_scripts/create/recipes.js`:**
- Andesite alloy: 4 loose andesite + tin ingot + flux gives 4; the mixer gives 6 without flux.
- Shaft: 2 alloy gives 4 (was 8).
- Horse crank: a new recipe. Horse Power's own recipe uses the 1.20 folder and format and never loads on
  1.21.1.
- Millstone: built on a TFC quern.
- Wrought iron tier: water wheel (lumber + wrought iron rods), basin (alloy + wrought iron sheet), press
  (wrought iron double ingot).
- Press: TFC double ingot → TFC sheet for 12 metals. Create's ingot→sheet recipes are removed.
- Rose quartz: opal, amethyst or ruby + 4 redstone (TFC has no nether quartz).
- Create steam engine: black steel sheet.
- Schedule: paper + black dye.

**Verified in game:**
- Scripts load with 0 errors (25 recipes added, 17 removed).
- `/kubejs hand` shows a black steel sheet carries `#c:plates/obsidian`.
- A creative-powered press turned a wrought iron double ingot into a wrought iron sheet on a depot.

**Config:** `config/create-server.toml` now has `maxBeltLength = 5` and `maxTrackPlacementLength = 128`
(TFG's values; on 1.21 the server config is global in `config/`).

**Seen once:** Create crashed at startup with "unbound value create:chocolate_bucket" in its RegisterEvent.
The next three launches were clean, so it looks like an intermittent load-order bug in Create/Registrate.
Keep an eye on it.

## 2026-12-02: brass and steam tier

**`server_scripts/create/recipes.steam.js`:**
- **Fornax:** the blaze burner is crafted directly from a wrought iron grate, 2 wrought iron sheets, charcoal
  and 5 fire bricks. TFC worlds have no blazes. The empty-burner recipe is removed.
  `kubejs/assets/create/lang/en_us.json` renames the block "Fornax" (the blaze model is unchanged).
- **Workbenches:** TFC workbenches (`#c:player_workstations/crafting_tables`) replace the vanilla crafting
  table in Create recipes, e.g. the mechanical crafter.
- **Mechanical pump:** needs a steel sheet (Ingenium age).
- **Tags:**
  - `#tfc:barrels` is added to `c:barrels/wooden`, for the fluid tank and item vault.
  - The TFC firepit, charcoal forge and grill are added to `create:passive_boiler_heaters`.

**Milling and crushing:**
- `kubejs/data/terraforma/recipe/{milling,crushing}` holds 85 recipes each, generated from the non-food quern
  recipes of TFC, Firmalife and AFC (ores, powders, dyes, flux, redstone, spices).
- Generator: `TerraFormaRoma/tools/quern2create.py <mods dir> <kubejs/data/terraforma/recipe>`.
- Each output gets a bonus third of its count: 25% chance on the millstone, 50% on crushing wheels.
- Food quern recipes (grain → flour, olive paste) stay on the hand quern. Create can't check "not rotten" or
  copy the food date, so rotten grain could turn into fresh flour.

**Verified in game:**
- Scripts load with 0 errors (27 added, 19 removed, 2 modified).
- `/give create:blaze_burner` shows "Fornax".
- A powered millstone ground rich hematite into hematite powder.

## 2026-12-02: Create finished (first pass)

- **Tracks:** `create:sleepers` now includes `#c:stones/smooth_slabs` (TFC smooth stone slabs). Create's own
  sleepers were vanilla stone slabs, which don't exist in TFC worlds. Tracks still take zinc nuggets, made
  from TFC zinc ingots (9 per ingot).
- **Steam Powered:** the bronze, cast iron and steel engines are rebuilt with a Create steam engine (black
  steel) in place of the piston, so steam belongs to the Vapor age.
  - The "cast iron" set uses wrought iron, through the iron tags.
  - The alternator (electricity) is removed.
- **Sand paper:** TFC white and yellow sand count as `c:sands/colorless`.
- **Worldgen:** Create's zinc ore is switched off (`kubejs/data/create/neoforge/biome_modifier/zinc_ore.json`
  = `neoforge:none`). TFC's sphalerite is the zinc source.
- **Verified:**
  - Scripts load with 0 errors (30 added, 23 removed, 2 modified).
  - A TFC smooth granite slab carries `#create:sleepers`.
  - The alternator recipe is gone, and the new bronze engine recipe exists.

**Deliberately left as is:**
- Grain/olive milling stays on the hand quern (food freshness; see above).
- No TFC heat data for Create's own metal items: the pack uses TFC's metals and sheets instead, so they rarely
  appear. Revisit if quests or recipes need them.
- Steam 'n' Rails tracks: most variants use vanilla wood slabs, which TFC doesn't have, so only the plain
  Create track (and S'n'R tracks for any slabs that do exist) is craftable. Revisit with Traveler's Railways or a
  TFC slab mapping.

## 2026-12-02: vanilla gaps and processing

**Vanilla gaps** (`server_scripts/tfc/replacements.js`):
- A temporary `countRecipes` check found 11 vanilla items with no recipe at all in the pack: chest, barrel,
  blaze rod, bucket, campfire, torch, crafting table, honeycomb, ink sac, water bucket, dirt.
- Wherever other mods ask for them, they're swapped: TFC chests, barrels and workbenches, `tfc:torch`,
  `tfc:firepit`, Firmalife beeswax, black dye, `#minecraft:dirt`, `tfc:wooden_bucket`, and steel rods for blaze
  rods.
- 226 recipes changed, 0 failed. Water-bucket ingredients are left alone.

**Mechanised processing** (`server_scripts/create/recipes.processing.js`):
- Heated mixer: 5 olive paste + 1000 mB water → olive oil water (TFC's pot recipe, mechanised).
- Heated mixer: 9 copper + 1 zinc → 10 TFC brass ingots, TFC's ratio. Create's 1+1 brass recipe is removed.

**Firmalife, TFC Aged Alcohol, Via Romana, TFC Astikor Carts:** these are native TFC add-ons and need no recipe
work. Their missing vanilla inputs (ink sac, chest) are covered by the swaps above.
- TFC Astikor Carts logs missing models for ArborFirmaCraft woods (e.g. `animal_cart/tamarack`). Those AFC-wood
  carts will show untextured: cosmetic, an upstream gap.
- Wine pressing (Firmalife grape stomping) is not mechanised, for the same food-freshness reason as grain.

**Intermittent startup crash (2 of about 31 launches so far):**
- Error: `Create.onRegister` → `AllAdvancements` → "unbound value create:chocolate_bucket".
- Our scripts don't touch Create's registration, and the next launch was clean each time.
- One loosely similar Create report exists: [Supplementaries #1845](https://github.com/MehVahdJukaar/Supplementaries/issues/1845),
  closed as "cannot reproduce".
- To do: a bisect loop. Launch about 6 times per variant, removing suspects such as Create Railways Navigator
  (it mixes into Create's main class), Moonlight/Via Romana and Data Anchor.

**Crash hunt (2026-12-02, 21:40–22:10):**
- **Mechanism:** Create's RegisterEvent handler forces `AllAdvancements` to load when the trigger-type
  registry is filled. Its chocolate-bucket icon needs the bucket item to be registered already. When that
  isn't true yet, the game crashes.
- **Every run's log** shows Cold Sweat starting the mod event bus early to gather its registries, which made
  it the top suspect.
- **Measured** (launch to title screen, run by a subagent):

  | Cold Sweat | Launches | Crashes |
  |---|---|---|
  | off | 11 | 0 |
  | on | 11 | 0 |

  - Overall the crash is now about 2 in 31 launches, roughly 6%. It couldn't be reproduced on demand, so the
    cause is not isolated.
  - Most Cold Sweat-off runs overlapped another session's heavy multiplayer test; there was still no crash.
- **Fix (verified 2026-12-03, see the diagnosis below):** `config/fml.toml` now has `maxThreads = 1` (was -1). NeoForge constructs mods on
  one thread, which removes the usual source of load-order races. Cost: title screen in 86 s versus 52–78 s
  before. Revert to -1 if load time matters more.
- If it shows up again: check whether `maxThreads = 1` was active, then bisect the suspects above with
  about 10 launches per step.

**Diagnosis with logging (2026-12-02, 22:15–22:30):**
- **Probe:** `kubejs/startup_scripts/terraforma/zz_registry_probe.js` (temporary) logs `[TR-REG]` lines when
  the fluid, item and trigger-type registries are filled. Each line says whether `create:chocolate_bucket`
  exists and how many items are registered. The lines go to `latest.log`, so ATLauncher's archived logs
  keep them for any future crash.
- **JVM argument** `-Dforge.logging.marker.registries=ACCEPT` was added. NeoForge only logs freeze and
  unfreeze steps under it, so it's of little use. It can be removed.
- **Healthy launch (one thread):** fluid (1,333 items) → item event: chocolate bucket present, 12,370 items
  → trigger_type: present.
- **Crash, caught on the first try with `maxThreads = -1`:**
  - Item event: chocolate bucket missing, only 11,711 items, so about 660 items were never registered, the
    size of Create's item set.
  - It then crashed before the trigger-type event with "unbound value create:belt_connector", the same code
    path with a different item.
  - Evidence: `docs/crash-evidence/2026-12-02-create-unbound/`.
- **Conclusion:** parallel mod construction sometimes leaves Create's Registrate without its items, most
  likely because another mod touches Create's registration classes on another thread during construction.
  Registrate isn't thread-safe. Creating mods on one thread (`maxThreads = 1`) removes that overlap, which
  explains why the setting fixes it. The exact add-on isn't identified, and with one thread it doesn't
  matter.
- **Verification (2026-12-03):**
  - 9 launches with `maxThreads = 1`: all healthy. Every one had the chocolate bucket present with exactly
    12,370 items at the item event, plus a trigger-type line.
  - Together with the earlier one-thread runs that's 11 healthy launches and 0 crashes, while `-1` crashed
    on the first try with the probe on.
  - Load time to the title screen: 54–88 s.
- **Cleanup:**
  - The `forge.logging.marker.registries` JVM argument is removed again (it logged nothing useful).
  - The probe script stays in until the pack is released. It costs nothing and would document any
    recurrence. Remove it before release.

## 2026-12-03: quests started

**Generator:** `TerraFormaRoma/tools/questgen.py`. Chapter outlines live in `tools/quests/*.py` (one Python
dict per chapter: quests with key, position, tasks, dependencies, shape, text). Run:
`python -I tools/questgen.py D:/atlauncher/instances/TerraFormaRoma`

**Output:**
- `config/ftbquests/quests/{data.snbt, chapter_groups.snbt, chapters/*.snbt}` (FTB Quests 2101, file version
  13).
- All text goes into `kubejs/assets/terraforma/lang/en_us.json` under `tr.q.*` keys. Quests reference those
  keys, so translations stay easy.
- IDs are stable hashes of chapter and quest keys, so regenerating keeps player progress.

**Format notes for 1.21:**
- Item stacks are `{count, id, components}`.
- Icons must be item objects. A plain string shows a placeholder picture.
- Tag tasks use an FTB Filter System smart filter (`ftbfiltersystem:filter` component, e.g.
  `item_tag(tfc:rock_knapping)`).
- Observation tasks: `observe_type` 0 = block, 1 = tag.

**Written so far:**
- Groups: Initium, The Ages, The Province, Tips.
- **Ave, Colonus!** (welcome, 4 quests).
- **Aetas Lapidea** (Stone Age, 22 quests): rocks → knapping → stone tools → straw/firepit → clay → pit kiln
  → native copper → saw → workbench → ingots → stone anvil → welding → **copper anvil** (capstone gear).
  Mechanic quests cover thirst, food and nutrition, and Cold Sweat body temperature.

**Verified in game:**
- FTB Quests logs "Loaded 5 chapter groups, 2 chapters, 26 quests".
- Group and chapter names resolve from the lang file.
- Item icons, observation-quest icons and dependency lines render.

**Added the same day:**
- **Aes** (Bronze Age, 20 quests):
  - working metal and the hammer → prospector's pick → cassiterite (bismuth and zinc optional) → bronze
    alloy → **bronze anvil**;
  - bronze pickaxe, supports and collapses, chisel;
  - grain → quern → bread; barrel → salt/brine and a first brew;
  - wheels → supply cart, plough → roads (Roads and Roofs base course plus cobble, flagstone or sett), tiled
    roof;
  - end gear.
- **Ferrum** (Iron Age, 19 quests):
  - iron ore → charcoal pit → bellows → bloomery → raw and refined bloom → wrought iron → **wrought iron
    anvil**, with optional tools and armour;
  - Create through horse power: andesite alloy → shafts and cogs → **horse crank** → casing → millstone,
    water wheel → mechanical press and depot, basin;
  - Via Romana charting map;
  - end gear.
- **Checker:** `tools/questcheck.py <instance>` checks every quest item id and tag against the mod jars and
  the pack's KubeJS tags, offline. It found `#tfc:foods/grains` and `#tfc:foods/breads`, which don't exist;
  they're fixed to `#c:foods/grain` and `#c:foods/bread`.
- **In game:** "Loaded 5 chapter groups, 4 chapters, 65 quests". The Aes and Ferrum maps render with
  correct icons and links.

**Not verified:** quest descriptions. The test bridge can't click quest nodes in FTB's screen, but
descriptions use the same lang mechanism as the titles, which do resolve.

## 2026-12-03: all quest chapters written (first full pass)

**9 chapters, 142 quests.** `questcheck` finds every item and tag. In game: "Loaded 5 chapter groups, 9
chapters, 142 quests". All chapter maps render.
- **The Ages:**
  - Aetas Lapidea (22) and Aes (20).
  - Ferrum (19).
  - Ingenium (20): fire clay → blast furnace → pig iron → steel → **steel anvil**; aqueducts (TFC's own
    `#tfc:aqueducts`) → pipes → pump → Firmalife sprinklers; windmills; brass → brass casing → electron tube
    → mechanical crafter; fornax → mixer → olive press line; sawmill.
  - Vapor (17): weak steel → black steel → **black steel anvil**; steam engine and boilers; Steam Powered
    engines; railway casing → track → stations → first train → schedules, signals, Steam 'n' Rails
    styling; packager and postbox → stock link and ticker → first delivery. Capstone: "The Governor Has
    Seen Your Trains".
  - Horreum (12): Imperial Charter → inventory connector → storage terminal, cables, TFC crates, crafting
    terminal, wireless → inventory interface → fed by rail → **officina** (factory gauges) → standing orders
    → "Provincia".
- **The Province:** Agricultura (21): farmland, compost, fertiliser, husbandry (eggs, wool, leather, milk),
  oven, mixing bowl, drying mats, jams, cellar → cheese, bees, greenhouse → vineyard → wine, aged drinks,
  olive oil.
- **Tips:** Consilia (7): sleep, clothing, backpacks, maps, Carry On, EMI and Ponder.

**Repo:**
- `TerraFormaRoma/` is now a local git repo (author Travelboy22; no remote, no push).
- `pack/` holds a copy of the pack's own files from the instance, refreshed with
  `tools/sync_from_instance.py`.

**Still open / ideas:**
- Quest descriptions are not checked in game (the bridge can't click FTB quest nodes). Open the book once
  by hand.
- A few chapter maps have long crossing dependency lines (end quests). Cosmetic.
- The quest count is 142 against the design's ~420. Each chapter has its spine and main branches; more
  optional side quests can be added any time in `tools/quests/*.py`.
- Grain and olive milling by machine, keeping food freshness, would need custom code.
- Remove `zz_registry_probe.js` before a public release. Public release itself (and a licence) is still
  undecided.

## 2026-12-03: water sources locked until red/blue steel

**Ways a water source block can be moved in this pack, and what each one now does:**

| Way | Before | Now |
|---|---|---|
| TFC wooden bucket | picks up; can't place a source (TFC default) | unchanged: picks up, pours only flowing water |
| TFC red/blue steel bucket | couldn't place sources (TFC default) | **places sources** (`tfc-server.toml` `metalBucketCanPlaceSources = true`) |
| Create open pipe end | placed sources | off (`create-server.toml` `pipesPlaceFluidSourceBlocks = false`) |
| Create hose pulley | placed sources | off (`fluidFillPlaceFluidSourceBlocks = false`) |
| Backpack pump upgrade (world mode) | made with a wooden bucket after the vanilla-bucket swap | recipe rebuilt to need a red or blue steel bucket |
| Vanilla bucket | no recipe in the pack | unchanged |

- **Verified in survival:** the red steel bucket picked up a source and placed it back (level 0). The wooden
  bucket picked it up, but emptied it only as level-7 flowing water.
- **The pump recipe:** KubeJS `replaceInput` didn't reach the backpack mod's `upgrade_next_tier` recipe type,
  so the recipe is removed and re-added as `terraforma:sophisticatedbackpacks/pump_upgrade`.
- **Still allowed:**
  - Pumps and hose pulleys can still **drain** sources into tanks. Draining moves water into machines, not
    into the world.
  - Aqueducts and pipes carry water as flowing water or in pipes.
  - After red/blue steel, Create still won't place sources: config switches can't follow progression.

## 2026-12-03: renamed, spawn climate, experimental warning, Charter

**Name:** the pack is now **TerraFormaRoma** (no space). It's renamed in the ATLauncher display name, the
repo folder (`F:\claude minecraft modding\TerraFormaRoma`), the README, docs, tools, script headers and
quest text.
- The instance folder `D:\atlauncher\instances\TerraformaRoma` is unchanged: it differs only in case,
  which Windows ignores.
- The internal ID namespace `terraforma:` (e.g. `terraforma:imperial_charter`) stays, so existing worlds
  keep working.

**Experimental-settings warning:** added Yeetus Experimentus (Modrinth). Verified: creating a TFC world
through the menu goes straight in, with no warning screen.

**Spawn climate:**
- TFC 4's temperature follows latitude. Sea-level average temperature, sampled in a real TFC world:

  | z | °C |
  |---|---|
  | −10,000 | −18 |
  | −4,000 | −4 |
  | 0 | +5 |
  | +2,000 | +10 |
  | +3,000 | +12 |
  | +4,000 | +15 |
  | +6,000 | +19 |
  | +10,000 | +30 |

  Rainfall was 200–330 mm.
- The default spawn (around (0, 0), ±4,000 blocks) gave 2.9 °C and −0.2 °C in tests: too cold.
- `kubejs/data/tfc/worldgen/world_preset/overworld.json` overrides TFC's preset with
  `spawn_center_z = 3000` and `spawn_distance = 1000`, so spawns fall at z = 2,000–4,000, about 9–17 °C.
- Verified in two new TFC worlds: one spawned at z = 2154 in a bitternut hickory forest, the other at
  z = 3102 on a coast.
- **2026-12-04, moved further south.** A playtest world spawned at z = 3036 and got Cold Sweat's "Inhospitable"
  at once. Its comfort floor is 50 °F (10 °C), and a 12 °C average band dips below that at night. Changes:
  - `spawn_center_z = 5000` (spawn_distance still 1000), so spawns fall at z = 4,000–6,000, about 15–19 °C (59–66 °F) average.
  - Cold Sweat `config/coldsweat/main.toml` (now versioned): Minimum Habitable Temperature 0.4 → 0.2 (50 °F → 41 °F), and
    the spawn grace period 6000 → 24000 ticks (one full day immune to temperature).
  - Verified in a new TFC world: spawned at z = 5575 in green grassland, Cold Sweat world temperature 65.8 °F at noon and 67.0 °F at midnight, no Inhospitable.
- **Terra Natalis 1.0.0** (`terranatalis`, Travelboy22's spawn climate picker, built in its own session) is in the pack.
  - The Create World screen's Game tab has "Spawn: Latium (Temperate, Normal)". Options: Latium (default, 12–20 °C, 200–400 mm), Aethiopia (tropical), Aegyptus (desert), Germania (cold), Thule (polar), and Fortuna (TFC's own spawn).
  - The search starts at the preset's spawn center, so `spawn_center_z = 5000` stays. Dedicated servers use `default_option` in `config/terranatalis-spawn-options.json`. `/terranatalis info` and `/terranatalis climate` show what a world got.
  - In the full pack: the button is there. An Aethiopia world spawned at 2952 73 8200, with a yearly average of 23.2 °C and 324 mm of rain, in green hills. Cold Sweat read 61.7 °F in rain. No errors.
  - Cold Sweat grants "Inhospitable" a few seconds after joining in most worlds, even at 60–75 °F, so it doesn't mean a cold spawn. Use `/temp get @s world`.
  - Not tested yet: a dedicated server.
- A KubeJS spawn-search fallback was tried and dropped. Fully generating candidate chunks at world creation
  used up memory and froze the game, and the cheaper ChunkData screen found nothing reliable. The preset is
  simpler and is TFC's own mechanism.
- **Test tooling bug** (reported to the overseer): the bridge's `mc_create_world`, and so `atl_test_run`,
  creates **vanilla** worlds, because TFC's `defaultWorldPreset` only applies in the Create World screen.
  For worldgen tests, create the world through the menu.

**Imperial Charter:** the recipe is rebuilt with TFC ingredient types:
- Wine: `tfc:and`(`#firmalife:foods/filled_wine_bottles`, `tfc:fluid_content` with fluid tag
  `firmalife:wine`). A bottle must actually contain wine.
- Cheese: `tfc:and`(`#firmalife:foods/cheeses`, `tfc:not_rotten`). Any cheese, not rotten.
- Plus `#c:ingots/black_steel`, `#create:packages` and 2 paper.
- Loads with 0 failed recipes. Verified in game (2026-12-03) by testing each recipe ingredient against sample
  stacks: an empty bottle, a bottle of water and rotten gouda are refused; a bottle holding red wine counts as
  wine; fresh gouda counts as cheese.

## 2026-12-04: thematic mods and side quests

**Mods added (99 jars now):**

| Mod | Why |
|---|---|
| Caupona 0.5.6 | Greco-Roman cooking: stew pots, frying pans, hypocaust bath, aspics. |
| TFC Textile (Cold Sweat edition) | Flax, linen, wool and silk clothing, scarves and furs, for Cold Sweat. |
| Via Equina | Horses auto-ride along Via Romana roads. |
| TFC Cast Iron Grill | A cast iron grill for firepits and Firmalife ovens. |
| TerraFirmaFurniture | Chairs, tables and shelves in every TFC wood. |
| TFC Stackable Piles | Stack whole item stacks on the ground. |
| TFC Volcanoes | Erupting volcanoes, hot springs, mineral deposits. |
| TFC Debark (CurseForge) | Strip bark from logs; bark powder. |
| Lychee, Kiwi | Libraries. |
| Cacophony-TFC | Ambient birds, frogs, crickets and wind that follow TFC climate and season. |
| TFC Glass Workshop | A powered glass press with iron, steel and ceramic moulds. Its recipe is already TFC (wrought iron sheets, brass mechanisms). |
| TFC Heat Treatment | Quench and temper perfect iron or steel tools and armour for bonuses; overheating ruins them. |
| TFC Ore Tooltips | Client only: ore tooltips show rock types and generation conditions. |

**Caupona integration** (`server_scripts/caupona/caupona.js`):
- Caupona's ingredient tags are filled with TFC foods.
- Its recipes swap vanilla metals and stones for TFC tags.
- The vanilla stonecutter is rebuilt from a wrought iron sheet and smooth stone.
- `tools/caupona_food.py` writes TFC food data (decay and nutrients) for 93 Caupona dishes.

**Other changes:**
- `kubejs/data/terraforma/curios/slots/gloves.json` defines the `gloves` Curios slot. TFC Textile uses the slot but never defines it.
- New quest chapter **Popina** (12 quests, the Province group): Caupona cooking.

**Side quests:** `questgen.py` now accepts `EXTEND` files that append quests to an existing chapter (`tools/quests/*_side.py`). The new optional side quests (heart icons) cover:
- foraging, soup, bed, vessels, torches and fishing;
- bark, loom, nets, lamps, bronze armour and sluices;
- Via Equina, horse armour, furniture, glassblowing, the glass press and quench and temper;
- flax and linen, clothes, furs, the grill, volcanic minerals and preserves;
- belts, fans, vaults and chutes;
- passenger cars, the departure board and chain conveyors.

Three new tips were added: volcanoes, the scarf and gloves slots, and warming up.

**Results:** 10 chapters and 189 quests; the checker finds every item and tag, and every dependency resolves. In game: 0 failed recipes, and FTB Quests loaded all 189.

**Rejected:**

| Mod | Reason |
|---|---|
| Firma: Civilization (ships) | No 1.21.1 build. Worth re-checking later: it would suit sea trade. |
| TFC Grooming Station | 1.20.1 only. |
| Dawn of Time | 400 vanilla-material blocks; too much recipe work for now. |
| TFC Black Powder Weapons | Anachronistic. |
| WoodenCog, Create TFC ports | Conflict with the pack's own Create integration. |
| TFC LumberJack | Makes lumber a grind. |
| Spindles TFC, Animals Trap | Need extra library mods. |

## 2026-12-04: Travelboy22's own mods

Three of Travelboy22's own mods, from the `_FINALS` builds:

**Create: Millrace 1.0.0**
- Recipes: the 7x7 wheel is as shipped (Ferrum level). The 9x9 swaps planks for `#c:sheets/wrought_iron`; the 11x11 swaps logs for `#c:sheets/steel`.
- Quests: in Ferrum, "The Millrace" (7x7) and "Going Bigger" (9x9). In Ingenium, "Your Own Wheel" (the bearing, after windmills) and "The Great Wheel" (11x11, after steel).
- Verified in game with a 7x7 wheel. TFC salt water and spring water both drive it: bottom 5/5, side 5/5, 2.67 RPM, 1152 SU. A fall down the other side reverses it.
- Rebuilt 2026-12-04 (Millrace commit 5b7e0e3, same file name): Create Ponder scenes for the 7x7/9x9/11x11 wheels and the Water Wheel Bearing. In game: the 11x11 plays "Generating Rotational Force using Big Water Wheels" and the bearing plays "Building a Water Wheel on a Water Wheel Bearing". No errors.
- Rebuilt again (Millrace commit a134d5a): model fix for the big wheels' grey hub caps and brackets (rendered as holes) and stretched wood. In game: an 11x11 wheel shows solid metal hub and brackets and normal wood grain.
- Rebuilt again (Millrace commit 4f2e4f0): every config value can also be set from `data/<ns>/millrace/settings/*.json`, so KubeJS can tune SU, speed and bearing size (keys in the mod's README). Materials accept `"enabled": false`. Andesite and brass wheels are metal outside with spruce inside, and copper has iron inside. All paddles look the same. In game: an 11x11 renders cleanly, `/reload` gives no KubeJS errors, and the server config only gained the new keys (7x7 still 1152 SU).
- Rebuilt again (Millrace commit 5ace8cd): bearing wheels more than one layer deep count every layer's water cells (a 5x5x9 drum needs 23 of 45 wet under it and 23 of 45 down one side, so one falling column no longer turns it; feed it from a trough along the side). Goggles show only the side that drives the wheel. The fixed wheels' paddles show their planks as one framed panel. No config or KubeJS keys changed. In game: a 7x7 renders cleanly, and `/reload` has 0 failed recipes and no Millrace errors in the log.
- Rebuilt again (Millrace commit acdbd78), model only: the fixed wheels' paddles and rims are cut from the texture at 1:1 pixels, so casing materials show as framed boards. In game: a 7x7 in daylight renders cleanly.
- Rebuilt again (Millrace commit 49ab0ba): bearing wheels have shape rules (70% of the outer edge filled; the rim held on at least 3 spokes, plus one per 4 blocks of reach; wheels reaching under 2 blocks are exempt). A wheel that breaks them assembles but stands still, and the goggles say why. New server keys `[bearing] minRimFill 0.7, minSpokes 3, spokePerReach 4, shapeRulesFromReach 2` (mod defaults, kept). The mod's first mixin (client-only, on Create's `ControlledContraptionEntity`) draws bearing wheels 0.02 smaller, against z-fighting with water. In game: title screen with no mixin errors. The test world's rimless plus-shaped bearing wheel disassembled, reassembled and rendered, then reported rim fill 0.44 and speed 0, as the new rule intends. A bearing wheel that passes the rules wasn't built.
- Rebuilt again (Millrace commit 28c2e4f): bearing-wheel size is measured as a circle, so the corners of a square wheel count and square wheels fail the edge rule. Water may run 1 to 3 cells inside the water ring, more on bigger wheels. Spokes are counted as face-connected lines from near the hub to the rim. New server keys `[bearing] waterInsetMax 3, waterInsetPerReach 6` (defaults kept). The render inset now also applies along the axle. In game: title screen with only the pack's existing warnings. The test bearing wheel reassembled and renders, and it still reports rim fill 0.44 and speed 0, as before. No Millrace errors.
- Rebuilt again (Millrace commit 3d4a9c9), text only: one handbook line reworded. In game: loads to the title screen with only the pack's existing warnings.
- Rebuilt again (Millrace commit a69724b), handbook only: the bearing pages are rewritten, there is a new "Shape Rules" entry and a page for pack makers on the data/KubeJS settings, and a format error is fixed. No code or config changes. In game: loads cleanly, and on joining a world Patchouli logs no Millrace handbook warnings.

**Traveler's Railways 1.0.0**
- Recipes: `minecraft:iron_ingot` becomes `#c:ingots/iron`, so TFC wrought iron works.
- Quests: in Ferrum, after Via Romana: Rutways, Stations, Signals and Junctions. The minecart network sits below Create trains, which stay in Vapor.
- Verified in game: a station sign on a straight rail on glass becomes a `station_rail`.

**Tom's Creative Crafting 1.1.0** (1.0.0 at first, then 1.0.1; see 2026-12-04 below)
- Quests: in Horreum, "Orders from the Horreum", after Officina and the Inventory Interface.
- Loads cleanly. Ordering through a factory gauge has not been tested in game yet.

**Results:** a clean startup with nothing new in the error list. Reload: 0 failed recipes, 603 modified. 198 quests.

**Create: Aquaeductus 1.0.0** (added after the other three)
- Water sources: the user decided to allow them, so the outlet keeps the mod's default (`outlet_places_sources: true`; the pack's override was removed). Only an outlet places a source, one at a time, straight down, and only when the block below holds no fluid; it needs a working aqueduct line from a lifter. Buckets and pumps still can't move sources until red or blue steel. The Ingenium "Aqua" quest points to it.
- Its own TFC recipes are used as shipped.
- Quests: a new row in Aes: De Aquaeductu, Channels, Arches, Cistern, Outlets, Noria, the Archimedes Screw and the Chain Pump. In Ferrum: the Bucket Chain.
- Verified in game:
  - A 5-section screw on a creative motor at 16 RPM lifted water for 80 SU, as specified, into a channel and outlet.
  - With the earlier override on, the outlet held 994 mB with air beneath it and made no source block.
  - With the default restored, an outlet holding 1000 mB over air placed one water source and emptied its tank. The setting is read when the world loads, so it changes only after a world reload, not after `/reload`.
  - The lower screw sections render with the head out of view; Entity Culling and Sodium did not hide them in static screenshots.
- Found while testing: running `/reload` in a loaded world crashed the server about a minute later with a StackOverflowError. TFC's food/heat item definitions recursed through ingredient matching (`ItemStackHooks` -> `FoodDefinition.matches` -> `Ingredient.getItems` -> ModernFix's defensive `ItemStack.copy` -> `ItemStackHooks` ...). It began in emi_loot's loot parsing and ended on a TFC rabbit tick. Aquaeductus is not involved. Fixed the same day; see the next-but-one section.
- 207 quests.

## 2026-12-04: Traveler's Railways 1.1.0 trains, Aquaeductus rebuild
**Traveler's Railways 1.1.0, now 1.1.2** (replaces 1.0.0) adds steam locomotives, coal tenders, cargo wagons, passenger coaches, couplers and home-built trains (Train Frames plus Train Controls, no fuel needed).
- Where it sits: carts, stations and signals stay in Ferrum. Locomotives and home-built trains are a steel-age (Ingenium) machine. Create's trains stay in Vapor (black steel) as the big step up.
- Recipes (`kubejs/server_scripts/travelboy/recipes.js`):
  - Steam locomotive: steel sheets, a Create fluid tank as the boiler, iron bars and two minecarts, instead of iron and a vanilla blast furnace.
  - Train Controls: an electron tube instead of redstone, so fuel-free trains also wait for Ingenium.
  - Schedule: black dye instead of an ink sac. No recipe makes ink sacs; they only drop from squid.
  - Wagons, coaches, tender, coupler and frames keep their recipes; their iron is any `#c:ingots/iron`.
- Fuel: in 1.1.0, TFC's bituminous coal and lignite were not fuel, so a tender full of mined coal showed "Fuel: 0". Traveler's Railways 1.1.1 fixes this in the mod: locomotive fuels come from `data/<ns>/locomotive_fuels/*.json` and the `travelersrailways:locomotive_fuels` tag, with bituminous coal 1600 and lignite 1200 built in. The pack's temporary `furnace_fuels` override was removed, so furnaces and Create blaze burners still don't take TFC coal. Verified on 1.1.1: a tender with only bituminous coal showed "Fuel: 8" and ran the train at 8 m/s, burning one coal.
- Quests: Ferrum "Rolling Stock" (wagon, coach, coupler; optional). Ingenium "The Iron Horse" (locomotive plus tender; after steel, Pipes and Stations) and "Home Built" (4 frames plus controls; after Electron Tube; optional). 210 quests.
- Verified in game: loaded with 0 failed recipes. The locomotive and tender placed and coupled. Driven with W, it ran 43 blocks on charcoal and stopped at the end of the line.
- Not tested: a scheduled run between named stations (the test bridge can't type into the station and schedule screens), home-built trains, hopper loading.

**Create: Aquaeductus** (rebuilt jar, same version)
- Waterlogging works: a screw section placed in water reports `waterlogged=true`.
- The screw lifts water with the motor turning either way (+16 and -16 RPM), filling the channel to 1000 mB both times.
- Spin direction: in quick screenshots, the thread appears to move toward the head in both cases, which is the lifting direction. Judged from stills, not video, so a human glance is still worthwhile.
- Rebuilt again 2026-12-04 (Aquaeductus commit 4e2abe3): Create Ponder scenes for every machine, section and aqueduct piece, plus new lifter water visuals (thin screw flights, brim-full pockets). In game: `/ponder createaquaeductus:archimedes_screw` plays "Lifting Water with an Archimedes Screw" and the aqueduct channel plays "Carrying Water in Aqueduct Channels". No errors. Config and data unchanged.

## 2026-12-04: `/reload` crash fixed, bug sweep
**The `/reload` crash** (and a possible random crash in normal play):
- Cause: ModernFix's `faster_ingredients` keeps an ingredient's item list in a soft reference, which Java may drop when memory is short. Rebuilding the list goes through ModernFix's `ingredient_item_deduplication`, which copies each ItemStack. Every new stack makes TFC look up its food and heat definition, which tests the same ingredient again, so the rebuild never finishes and the server dies with a StackOverflowError. `/reload` makes it near certain, but memory pressure could set it off in normal play.
- Fix: both options off in `config/modernfix-mixins.properties` (`mixin.perf.faster_ingredients=false`, `mixin.perf.ingredient_item_deduplication=false`). That config is now synced into the repo. The cost is a little memory and recipe-lookup speed.
- Verified: seven `/reload`s across two game sessions, standing where the old crash happened and with TFC animals and food around. No crash.

**Broken data in other mods**, fixed with KubeJS data overrides (each was logged as an error and silently did nothing):
- Breaking TFC magma rock dropped nothing. TFC Cold Sweat replaces the loot tables with the 1.20 format. Kept its intent (drop the raw rock's loot) in the 1.21 format; a basalt magma block now drops a loose basalt rock.
- Farmer's Delight TFC "pie crust from pie dough", Create Deco "dye a placard white" and TFC Things "fire sling ammo" recipes failed to load (old result format, a bad ingredient, a tag written with a leading `#`). All three load now.
- TFC Tumbleweed: the loot table used the 1.20 `killer` condition, so tumbleweeds dropped nothing. Its spawn-block tag referred to `#tfc:plants`, which TFC 4.x no longer has, so the whole tag failed and tumbleweeds likely never spawned. Both fixed; the old tag entry is now optional.
- EMI showed a raw key for Textile's "Insulation Knapping" category. Added the name.
- Hidden from EMI (`kubejs/client_scripts/terraforma_hidden.js`): items that exist but can't be made and have no textures. TFC Astikor Carts registers all its carts, plows and wheels in the 47 ArborFirmaCraft woods (plus crimson/warped) with no recipes or models. Also Textile beta's gloves and apron, and Via Romana's internal warp block.

**Tested in game this time:**
- Aquaeductus bucket chain: 9-block lift into a cistern at about 16 mB/t from 32 RPM (0.5 mB/t per RPM, as documented).
- Aquaeductus chain pump: lifts into a cistern.
- Aquaeductus noria: turns on flowing water and fills a cistern beside its top at 10 mB/t.
- Millrace water wheel bearing: a 5-block plank cross assembled with an empty hand. With water under it and falling down one side, it turns at 2.67 RPM (8/(N+1) for N=2), as documented. With water only underneath it stays still, which is the intended spin rule.

**Left as they are (harmless or cosmetic):**
- Loot tables and recipes for mods that aren't installed: Steam 'n' Rails tracks for other wood mods, Create Connected dye depots, Create Factory Logistics' barrel packager and chemical gauge, and FD TFC food data for Create Crafts & Additions cakes.
- JEMI can't show Factory Logistics' chemical network-link recipe (Mekanism isn't installed).
- The `c:foods/raw_meat/bacon` tag fails because FD TFC removes raw bacon.
- The TFC field guide's cheese, curdled milk and barley bread pages show no recipe; those recipes are replaced in this pack.
- Missing models: Caupona loaf-heap walls and the TFC Things gem display holding prismarine crystals.

## 2026-12-04: last three features tested in game
- **Traveler's Railways 1.1.1:**
  - Two stations named through the Station Sign screen.
  - A steam locomotive, with a coal tender placed right behind it, coupled into one 3-car train.
  - A two-stop looping schedule. It stops at each station, waits 3 s and runs on, lap after lap.
  - A tender placed 3 rails back didn't couple by itself, and the Coupler said it was too far. Placed adjacent, it coupled. That matches "right behind it" in the handbook.
- **Traveler's Railways 1.1.2** (chunk-loading fix: parked trains far from players let their chunks unload, and a scheduled steam train with no fuel no longer loads chunks) replaced 1.1.1.
  - Retest: the saved scheduled train loaded and kept running its loop. It stopped at Ostia and pulled away, and burned coal from the tender (32 down to 28).
- **Home-built train:**
  - Built from 3 Train Frames, Train Controls, a chest and planks: "Train assembled: 3 cars" and the Home Built advancement.
  - Driven at 5 m/s. It stopped by itself at the end of the track.
  - Taken apart with sneak plus right-click: the blocks came back, and the chest kept its coal.
- **Tom's Creative Crafting 1.0.0: crashes the server on the first order.**
  - Create: Factory Logistics 1.6.1 overwrites `PackagerBlockEntity.attemptToSend`, so any item list throws "Not supported". TCC's `CraftGauges.fire` calls Create's `LogisticsManager.performPackageRequests` directly.
  - The terminal's plan preview also stayed on "Checking the factory...".
  - Reported to the TCC session with the fix route: CFL's `GenericLogisticsManager` / `PanelRequestDispatcher`.
  - The test helper that builds the factory is kept outside the pack. It's a port of TCC's dev `/tccdemo` as a KubeJS script.
- **Fixed in Tom's Creative Crafting 1.0.1, now in the pack.**
  - With CFL installed, it sends through CFL's generic logistics manager by reflection.
  - It counts arrivals itself, because CFL 1.6.1's packager never reports new items.
  - In-game retest on a fresh factory: the plan preview showed 3 Smooth Stone crafted through Stone from 3 cobblestone. The order went through with no crash. 3 Smooth Stone arrived in storage and the Orders list showed "Done 3/3".
- **Tom's Creative Crafting 1.1.0** (TCC commit 9f96c1c): two Ponder scenes, client-side only; order logic unchanged from 1.0.1. In game: `/ponder toms_storage:storage_terminal` shows Create's terminal scene, then "Ordering Crafts from a Tom's Terminal"; the Inventory Connector plays "Linking Tom's Storage to a Create Network". No errors.
- Running the game re-saves the FTB quest files in its own format. Re-run `tools/questgen.py` before syncing, so the generated files stay the source.

## 2026-12-04: Create: Gradus (tiered transmission) added
- **Create: Gradus 1.0.0** (`creategradus`, Travelboy22's Greate-style add-on, built in its own session) gives every shaft, cogwheel, gearbox, belt and chain drive a tier. A network that turns faster or carries more load than its weakest part allows stalls (Create's overstress; nothing breaks), and the goggles name the part.
  - Limits (mod defaults, kept): andesite (Create's own parts) 64 RPM / 2048 SU, bronze 96 / 4096, wrought iron 128 / 8192, steel 192 / 16384, black steel 256 / no load limit. Millrace and Aquaeductus blocks are not tiered.
  - Recipes (`kubejs/server_scripts/create/recipes.gradus.js`): shafts from two TFC rods (2 shafts), large cogwheels from a shaft and a TFC sheet (`c:sheets/<metal>`; TFC has no `c:plates`). Cogwheels (shaft + ingot), gearboxes and conversions are the mod's own and take TFC ingots through `creategradus:ingredients/<tier>`; the mod's fallback recipes stay off.
  - Quests: Ferrum "Gradus" (advancement `creategradus:root`), Bronze and Wrought Iron Transmission, optional "Overloaded" (stall_cleared advancement); Ingenium Steel Transmission; Vapor Black Steel Transmission. `questgen.py` gained an `advancement` task type. 216 quests.
  - In game: a line of Create shafts driven at 96 RPM stalls with "Transmission overloaded ... tier (Andesite) allows only 64 RPM"; the same line in bronze runs at 96/96. Recipes load (0 failed); reload with no KubeJS errors.
- **Gradus jar update** (same file name, mod commit 0de0050): andesite/brass casings encase metal shafts and cogwheels into tiered encased blocks that keep their tier; metal gearboxes show metal shaft stubs; Create's metal girder is refused on metal shafts; tool tags. In game: brass casing on a bronze shaft gives `brass_encased_bronze_shaft`, which runs at 96 RPM and stalls at 128 ("tier (Bronze) allows only 96 RPM").
  - The TFC shaft and large cogwheel recipes now keep the mod's recipe ids (`creategradus:<tier>_shaft` etc.), so the Wright's Gradus book shows them; before, the book logged them as missing. Only the off fallback recipes are still logged as not found (harmless).
  - Next Gradus jar (mod commit f29acfc): the book shows the main or the fallback recipe behind a Patchouli flag, so it no longer looks up recipes that aren't loaded. In game: 0 creategradus book warnings, and the Shafts page shows the two-rod recipes.
  - Next Gradus jar (mod commit e6995dd): 4 Ponder scenes (speed limit, stress limit, cogwheel speed-up, encasing) on every metal part and on Create's andesite-tier parts after Create's own scenes. In game: `/ponder creategradus:bronze_shaft` plays "Speed Limits of Tiered Parts"; `create:shaft` still opens on Create's own scene first. No errors. The scene text quotes the default tier limits, which this pack keeps; change both together if the tier files are ever changed.

## 2026-12-04: Traveler's Railways 1.2.0
- **Traveler's Railways 1.2.0** replaces 1.1.2: early-railway train models (1825-1830 style) with turning wheels, built trains on wooden underframes, and signs, signals and junction signs in all eleven vanilla woods. Item ids are unchanged; old signs load as spruce.
- Recipes: the signs now use the mod's own `travelersrailways:crafting_wood_sign` type, and the pack's mod-wide `replaceInput` (vanilla iron to `#c:ingots/iron`) no longer reaches it. Station, signal and junction signs needed vanilla iron, which TFC players don't have. `travelboy/recipes.js` re-adds those three with the same ids and type, using `#c:ingots/iron`. In game: a redstone torch, a TFC wrought iron ingot and TFC oak planks give 2 "Spruce Block Signal"; birch planks give "Birch Block Signal". TFC planks and signs count as spruce (as the changelog says for other mods' wood).
- Quests: tasks match by item id, so Ferrum's signs and Rolling Stock and Ingenium's Iron Horse and Home Built are unchanged. Recipes: 0 failed, and reload has no KubeJS errors.
- Train test in `claude-smoke-test`: the saved 1.1.2 scheduled steam train loaded. Ostia's station rail kept its name (now `wood=spruce`). With the tender holding only `tfc:ore/bituminous_coal`, the train stopped at Roma and then at Ostia (schedule index 1 to 0 to 1). It burned 3 coal (32 to 29), and the firebox refilled to 1600.
  - Before that, the loop had to be repaired. Two `fill … air` clean-ups from the Millrace wheel test had removed the Roma station rail, 20 rails and a stretch of the ground under the track. It was restored by hand; the cause wasn't the mod.

## 2026-12-04: Traveler's Railways 1.3.0
- **Traveler's Railways 1.3.0** replaces 1.2.0. Every recipe takes iron as `#c:ingots/iron` and copper as `#c:storage_blocks/copper`, the wood-sign recipes included. So the pack's sign workaround and its mod-wide iron `replaceInput` were removed. TFC planks named like a vanilla wood (`tfc:wood/planks/oak`, birch, ...) give that wood; TFC-only woods give spruce. Exit and Combo signals take pink dye instead of green. The mod's locomotive now needs copper blocks, but the pack replaces it with its own steel recipe, so nothing changes there. The schedule (black dye) and Train Controls (electron tube) tweaks still apply. Quest item ids are unchanged.
- In game: 0 failed recipes. A redstone torch, a TFC wrought iron ingot and TFC oak planks give 2 "Oak Block Signal". The saved scheduled train stopped at Ostia, then Roma (schedule index 0 to 1 to 0), on bituminous coal from the tender (27 to 26).

## 2026-12-05: Distant Horizons, shaders, anvil helper
- **Distant Horizons 3.4.0** (Modrinth) draws simplified terrain far past the normal view distance. Defaults in `config/DistantHorizons.toml`:
  - LOD distance 128 chunks (2048 blocks), not the default 256.
  - 4 worker threads at 75% run time, not 8 at 100%, so TFC's server thread keeps its CPU.
  - LOD biome blending 1 (not 3), single-pass fade into vanilla chunks, single cloud layer, at most 2 extra detail levels when zoomed in.
  - Auto-updater off, so the pack controls the version.
  - Generator left on FEATURES with surface-then-chunks.
  - Vanilla view distance 10 and simulation distance 8 (`options.txt`; they were 12 and 12): DH covers the distance, and TFC's block ticking is expensive.
  - Java runs with ZGC (`-XX:+UseZGC -XX:+ZGenerational` in the instance's Java arguments), because DH warns about G1 stutter.
  - DH also warns once in chat that Chunky can leave holes in LODs; left on as a reminder.
- **Iris 1.8.14-beta.1** (the Iris build for Sodium 0.8), with four shader packs from Modrinth. Each has a settings file `shaderpacks/<zip>.txt`; the zips stay unmodified. Iris shadow distance is capped at 12 chunks.
  - **Visual Vibrance 0.3.5a, the default:** Vibrant Visuals style with pixel-locked shadows and light, which fit Minecraft's blocky look. Shadows 128 blocks at 2048 resolution, 4 samples, DH ambient occlusion 16 samples, bloom quality 0.5; flood-fill light stays off.
  - **Complementary Reimagined r5.10.1, balanced:** High profile with shadows 128, lightshafts 1, block reflections 1, light rain puddles, leaf-shadow optimisation, and pixelated shadows and block light.
  - **Complementary Unbound r5.10.1, best looks:** detail 3, clouds 3, puddles 2, 8x anisotropic, leaf-shadow optimisation, pixelated shadows and block light. Colored-light voxels stay off: Complementary's block list has no TFC blocks, so TFC torches and lamps would stay white.
  - **MakeUp Ultra Fast 9.6b, for weak PCs:** medium shadows, no colored shadows. It is the only one that knows TFC blocks (about 420), so TFC plants wave in it.
  - All four support Distant Horizons. BSL (no TFC support) and Lantern (no DH support) were tried and removed. TerraFirmaGreg's Complementary fork knows TFC blocks, but it is only published for 1.20.1 and may not be redistributed as a file.
  - Credits and licenses:
    - Complementary (Complementary Development): its license allows modpacks only through Modrinth or CurseForge, unmodified, and credited on the pack page when enabled by default.
    - Visual Vibrance (jbritain): may not be redistributed where anyone gains money, so the pack must stay free.
    - MakeUp Ultra Fast (XorDev).
  - In game: all load. Complementary logs "Unknown variable: BIOME_PALE_GARDEN" and similar for biomes from newer Minecraft; harmless. Visual Vibrance renders with blocky, texel-aligned shadows under a test canopy, and the DH far terrain shows. FPS was not measured.
- **Perfected Anvil Helper** (Vizzy, derived from Simon's TFC Anvil GUI, CC BY 4.0), the anvil screen with numbered technique buttons, a 0-140 ruler and a hit chart, as in TerraFirmaGreg Modern. Copied from that instance into `resourcepacks/` and enabled in `options.txt`.
  - Minecraft dropped it as incompatible (it was made for 1.20.1, pack format 15), so its `pack.mcmeta` now also lists format 34. That change is noted in its README; the texture is unchanged.
  - In game: the TFC anvil screen shows the helper, lined up with TFC 4.2's layout.
- `tools/sync_from_instance.py` now also versions the DH and Iris configs, `resourcepacks/`, the shader settings files, and the options.txt keys the pack sets (`pack/options.txt`).

## 2026-12-05: Liber Coloni, the pack's field guide (in game and on the web)
- **In game:** a Patchouli book, "Liber Coloni" (`patchouli:liber_coloni`), with 12 categories, 39 entries and about 135 pages.
  - Contents: start here, starting out (Terra Natalis, climate, Cold Sweat, water, anvil helper), what's different (recipe and rule changes), Create in TFC, Millrace, Gradus, Aquaeductus, Traveler's Railways, the Horreum, province life, visuals and performance, known quirks.
  - Links point into TFC's Field Guide where TFC explains a topic.
  - It is a Patchouli "external" book in the instance's `patchouli_books/liber_coloni/` folder, versioned as `pack/patchouli_books/`. Patchouli 1.21 doesn't load `book.json` from KubeJS data; it reads only mod jars and that folder. **The pack export must include `patchouli_books/`.**
  - Every player gets it on first join (`kubejs/server_scripts/terraforma/fieldguide.js`, called from `main.js`). A lost copy is crafted from a book and any red dye (`terraforma:liber_coloni`).
  - New quest in Ave, Colonus!: "Liber Coloni", with a book button opening it (217 quests). The button itself wasn't clicked in game.
- **Source:** `tools/fieldguide/*.py`, one module per category, and `tools/fieldguide.py`, which writes the book.
  - Patchouli cuts text off instead of flowing it, so long text is split onto extra pages. The split measures book lines (about 26 characters, 15 lines a page, 13 under a title).
  - The script checks links between entries.
  - Run `python -I tools/fieldguide.py <instance>` after editing.
- **Website:** `tools/fieldguide_site.py <instance>` builds `site/` from the same content.
  - Item icons and names come from the instance's jars and the vanilla client jar, so the site is built locally and committed.
  - There is a sidebar with search and a Roman light/dark theme. Crafting pages describe the recipe in words; full recipes are only in game (EMI).
  - The idea follows TerraFirmaCraft's Field-Guide site; the code is our own.
  - `.github/workflows/fieldguide-pages.yml` publishes `site/` to GitHub Pages on a push to main. To go live: push the repo, make it public (or use a plan with private Pages), and set Settings > Pages > Source to "GitHub Actions".
- **Verified in game:** the book is given on join, opens, and every category is listed. The spotlight and crafting pages render (the millstone recipe shows), long pages aren't cut off, and Patchouli logs no missing recipes or items for it.
- **Verified in the browser:** the site's index and an entry page render.
- **Not verified:** whether TFC horses work the horse crank, and how players reach Beneath. The book leaves both out.
- **Railway Handbook fix:** the pack's steel locomotive recipe now keeps the mod's id `travelersrailways:steam_locomotive` (it was `terraforma:travelersrailways/steam_locomotive`). The handbook's Steam Locomotives page looked the recipe up by that id and logged "not found". In game: no warning, and the page shows the steel recipe (iron bars, steel sheets, fluid tank, minecarts). Liber Coloni's steam train entry shows the same recipe. The handbook text still describes the mod's copper-and-iron locomotive.

## 2026-12-05: keybinds, EMI, quest links and task names (from the user's playtest)
- **Keybinds** (`tools/keybind_defaults.py`, applied to `options.txt`; all keybinds are now versioned in `pack/options.txt`).
  - Every key needed in the world has one of its own: K shaders on/off, O shader packs, J TFC GenViewer (was K), B backpack, N Tom's wireless terminal (was B), M map, H chisel mode (was M), G auto ride, Z/X gaits, R cart action.
  - Rarely needed or clashing keys are unbound: Kubedex, Xaero new waypoint, Curios, Iris reload, Railways Navigator overlay, Astikor slow, Xaero enlarge minimap, creative toolbars, FTB filter keys, FPS Reducer, FramedBlocks cull, and most of Jade's keypad keys.
  - No in-world clashes are left. Menu-only keys (JEI, FTB Quests' editor, Create's modifiers) still share keys inside their own screens.
  - Liber Coloni has a new "Keys Worth Knowing" entry.
- **EMI** (`config/emi.css`, now versioned): favorites sidebar 20 x 20, item index sidebar 40 x 40.
- **Quest "read more" links fixed.** FTB Quests 2101's "open in guide" button sends a `guide:` click event that nothing handles, so it never opened anything, TFC's guide included.
  - `questgen.py` now turns `guide_page` into a gold, underlined "Read more in TFC's Field Guide" or "Read more in Liber Coloni" line at the end of the description. Its click (`open_url` `docs:patchouli,<book>,<entry>`) is FTB's own route to Patchouli.
  - A quest may list several pages; Welcome links both books. A wrong link (glassworking is `crafting/glassworking` in TFC 4.2) was fixed, and all 41 links are checked against the books.
  - In game: the lines show in the quest. Clicking them could not be tested with the test bridge, whose clicks don't move the real pointer.
- **"Smart Filter" task names.** Tasks that accept a tag or several items now show a real name: hand-written ones for tags and mixed lists (`FILTER_NAMES`), otherwise the words all the items' names share, such as "Any Bronze Ingot". The generator stops if a new one has no name.
- **Not done:** TFC GenViewer can't mark the player's position (it opens centred on the player). That would need a small add-on mod; GenViewer is MIT licensed.

## 2026-12-05: GenViewer Marker (player position on the world viewer)
- **GenViewer Marker 1.0.0** (`genviewermarker`, Travelboy22's client-only add-on, built in its own session; sha1 8a02f4de...). On TFC GenViewer's in-game viewer (J) it draws an arrow at the player, turned the way they face, and "You: x, y, z" in the map's top-left corner. Servers don't need it.
- In the pack: it loads with no errors or warnings. The viewer could not be opened with the test bridge, because GenViewer reads the physical key state and has no command to open it. Opening it with J in the pack still needs a real key press.
- Liber Coloni's keys page already lists J for the viewer.
- **Everyone may use the viewer.** On a dedicated server, TFC GenViewer refuses the viewer to every player until an operator runs `/tfcgenviewer disable_permissions`, and there is no config option for it. The pack runs that command itself the first time a world starts, on servers and in single player (`kubejs/server_scripts/terraforma/genviewer.js`, `ServerEvents.loaded`).
  - It runs only once per world (flag `terraforma_genviewer_open` in the server's persistent data), so an admin who turns the permission system back on keeps that choice.
  - In game: the KubeJS log shows the line on world load, and the command then answers "The permissions system is already disabled".
  - The marker add-on passed a dedicated-server test in its own session.

## 2026-12-05: Create: Aquaeductus feeds TFC's aqueducts (breaking)
- **Aquaeductus rebuilt (mod commit 3d4831c, sha1 3c6e2c7b...).** The mod's channel, arch and outlet blocks are removed; any already in a world disappear.
  - Lifters pour down a chute into the block in front and one down. The noria fills an aqueduct beside its wheel, one block below the top.
  - Those spots take TFC's own stone aqueducts. A running machine keeps the line full, and its far end spills flowing water. **No more source-making outlets:** before red or blue steel buckets, water now arrives as flowing water from aqueduct ends.
  - New Aqueduct Well: the bottom of a bucket chain in an aqueduct line, for lifting in stages.
  - Screws and chain pumps take only world water, never from a tank.
- **Quests:**
  - The Aes row is now De Aquaeductu → Aqueducts (8 TFC aqueducts; it keeps the old "Channels" quest key) → Noria and Cistern (optional) → Archimedes Screw → Chain Pump (optional). The Arches and Outlets quests are removed.
  - Ferrum adds "Lifting in Stages" (Aqueduct Well) after the Bucket Chain.
  - Ingenium "Aqua" no longer mentions outlets. 216 quests.
- **Liber Coloni:** the Aquaeductus category, "Moving Water" and Known Quirks are rewritten.
- **In game:** 0 failed recipes, no Aquaeductus or Patchouli warnings. A lifter feeding a TFC aqueduct wasn't built in the pack; the mod's 24 GameTests with TFC cover that.

## 2026-12-05: Opera quest chapters, fuller Horreum, wireless terminals, DH on servers
- **New quest group "Opera"** with a chapter for each big content mod, each opening from the age where it starts: Create: Millrace (10 quests), Create: Gradus (9), Create: Aquaeductus (9), Traveler's Railways (12) and Sophisticated Backpacks (12).
  - The Travelboy22 mod quests that sat inside the age chapters (Aes, Ferrum, Ingenium, Vapor) moved there and were expanded: mill materials and the bearing's shape rules, Gradus gearing and encasing, a self-running line, path and pre-signals, a freight line, the Aqueduct Well.
  - Sophisticated Backpacks leaves out upgrades that need ender pearls (TFC has none).
- **Horreum (the capstone) gets Tom's full set:** advanced wireless terminal, filing cabinet, open crate, inventory proxy, filters, inventory hopper, level emitter, framed cables. "Provincia" now also needs "Orders from the Horreum" (Tom's Creative Crafting). 251 quests in 15 chapters.
- **Tom's wireless terminals were uncraftable:** they need an ender pearl, and the advanced one netherite. The wireless terminal now takes an emerald; the advanced one is a wireless terminal plus 2 black steel sheets and a TFC lens (`toms_storage/recipes.js`).
- **questgen.py:**
  - It now stops on quest items or icons that no mod has.
  - Mod handbooks are written `book:<patchouli id>` (a Patchouli guide book, matched by its book id), because they aren't items of their own. The first draft showed a "?" for them.
- **Distant Horizons on servers:** with DH on the server, clients get existing LODs from the server and the server generates more on request, so players needn't explore. The pack caps that at 256 chunks per player (`maxGenerationRequestDistance`, `maxSyncOnLoadRequestDistance`; DH's default is 4096) to protect a TFC server's CPU. Liber Coloni explains it.
- **In game:** 0 failed recipes (45 added), all new chapters render with correct icons after `/ftbquests reload`. The new wireless recipes weren't crafted by hand.

## 2026-12-05: release preparation
- **Repository:** new README (the pack, the ages, Travelboy22's mods, installing, building, credits), MIT license for the pack's own files, `MODS.md` (every mod with authors, license and links, from `tools/credits.py`), and a `.gitignore` for worlds, logs, jars and built packs. No personal data in the repo; all commits are Travelboy22's.
- **CurseForge ids** for every third-party file, read from curseforge.com in the built-in browser (`docs/release/cf_ids.json`): 101 of 106 exact.
  - Immersive Optimization steps down from 0.3.0 to 0.2.0, the newest NeoForge 1.21.1 build on CurseForge.
  - Not on CurseForge for 1.21.1, bundled in overrides because their licenses allow it: Create: Steam Powered (GPL-3.0), TFC Ore Tooltips (MIT), Via Equina (CC0), Tom's Simple Storage in TFC (MIT).
  - Perfected Anvil Helper stays bundled (CC BY 4.0): CurseForge's copy is the 1.20.1 file.
- **`tools/cf_export.py`** builds the CurseForge zip: a manifest referencing 97 mods and 4 shader packs, plus overrides (config, kubejs, defaultconfigs, patchouli_books, shader settings, the anvil pack, the pack's options.txt). Travelboy22's 7 mods are referenced from `docs/release/own_ids.json` once uploaded; until then `--draft` bundles them.
- **Terra Natalis final build** (still 1.0.0, md5 3f867f56...): a fix for grass counted as water, new config keys, KubeJS events and tags. In game: a new world's Latium spawn at 120 65 4872 (16.2 °C, 294 mm). Immersive Optimization 0.2.0 loads without errors.

- **Traveler's Railways 1.5.0 final** (from 1.3.0, sha1 0affb9c5...). New since 1.3: station boards, train names, T-shaped built cars up to three wide and high, braking for signals beyond junctions, and a fuller handbook. 1.5 adds modpack configs, a client config, boiler and cushion tags, and KubeJS schemas and events. The recipes the pack edits (locomotive, train controls, schedule) are unchanged.
  - Quests: optional "The Station Board" and "A Train With a Name"; "Home Built" mentions T-shaped cars (253 quests). Liber Coloni: Station Boards, Naming Trains, Wide and Tall Cars.
  - Tested in game together with Gradus, GenViewer Marker and Aquaeductus finals (see below).

- **Create: Gradus final** (1.0.0, mod commit d5998a7, sha1 f22b7d97...): server config (limit multipliers, tier overrides, overload action, default STALL), client config, stall events and KubeJS integration, and periodic re-checks so a config change clears a stall. Tiers, tags and recipes are unchanged; no quest or book changes needed. **Not yet tested in game** (both client slots taken).

- **GenViewer Marker final** (still 1.0.0, sha1 a84a700f...): client config `genviewermarker-client.toml`, also editable in game (arrow or dot, size, colours, facing text, label corner, world spawn marker, other players, an edge arrow when off the map). Defaults kept: arrow at scale 1.5, coordinates top left, spawn and players off. The server permission step is already covered by the pack's `genviewer.js`.

- **Create: Aquaeductus final** (mod commit 69edbea, sha1 11f4d061...): machine values move to `config/createaquaeductus-common.toml` (the mod no longer ships its `aquaeductus/*.json`; the pack has none), an optional KubeJS plugin, and the noria's `drain_world_water` now works (still off). No quest or book changes needed.
- **In game, with all four new finals** (Traveler's Railways 1.5.0, Gradus, GenViewer Marker, Aquaeductus): 0 failed recipes, 12/12 scripts, no errors from any of them, and no Patchouli warnings. Their new config files are created, and the Station Board exists.

- **Create: Millrace final** (1.21.1 commit 3e56701, sha1 a090eec8...): a new server config (`config/createmillrace-server.toml`: wheel speed, stress and upgrade costs, the bearing's rim and spoke rules, and the spin rule), a public API and optional KubeJS events. The recipe ids are unchanged, so the pack's 9x9 (wrought iron sheets) and 11x11 (steel sheets) overrides still apply. Tested in game: 12/12 scripts, 0 failed recipes, no Millrace errors, the config is filled with defaults, and the Bearing exists. Liber Coloni and the Opera quests already match the rules (70% rim, 3 spokes plus one per 4 blocks, glueless front layer, upgrade costs 2/3/4).

- **Tom's Creative Crafting 1.2.0 and the new Tom's Applicable Energies 1.0.0** (from `_FINALS`, 16:21 build). TCC now links storage with a Stock Link straight on an Inventory Interface (no packager), sends ingredients to the packager whose sign has the address, and orders more with middle-click. TAE adds the Pattern Provider (9 patterns, processing/crafting/mechanical) and the Pattern Handbook; with both mods, one terminal order screen covers gauges and providers. The provider's crafting table in its recipe becomes any TFC workbench through the pack's global swap. The 16:21 TAE build crafted Crafting patterns only against `minecraft:crafting_table`, which TFC cannot craft. The Tom's session fixed it (TAE 1.21.1 9a0d9d8: any `CraftingTableBlock` or the `tomsapplicableenergies:crafting_stations` tag), and the 19:15/19:19 rebuilds of both jars are in the pack (TCC sha1 ebf7a961..., TAE sha1 33d1e93b...). In game the provider facing a TFC oak workbench reads "Fills: Oak Workbench" in Crafting mode; a full order could not be scripted (the test bridge's clicks do not paint pattern cells). New Horreum quest "The Pattern Provider" (provider plus handbook), now required for Provincia; "Orders from the Horreum" and Liber Coloni's Crafting to Order describe the new set-up. Tested in game: 12/12 scripts, 0 failed recipes, no errors from either mod, 254 quests load.

- **Pack screenshots** in `_FINALS/curseforge/TerraformaRoma/screenshots/`: three landscapes with Visual Vibrance and Distant Horizons (day, coast, dusk), the quest book, Liber Coloni, and one feature shot each from the Millrace, Traveler's Railways, Aquaeductus and Tom's Applicable Energies galleries. The pack shots are 960x540 (the test window size).

- **Final jars, by SHA-256** (overseer check): Traveler's Railways 1.5.0 (20:48), Tom's Creative Crafting 1.2.0 and Tom's Applicable Energies 1.0.0 (20:58) replace the earlier builds of the same versions (only a CI compile fix changed). All 8 own jars now match `_FINALS`.
- **Quests against the final mods** (changelogs, books): Millrace gains Copper Fittings and Industrial Iron (all five wheel materials now have quests); Traveler's Railways gains Curves and Slopes and Liveries, and Liber Coloni gains Storage on Board and Liveries pages. Gradus, Aquaeductus, TCC/TAE quests already matched (the pack's own Gradus rod/sheet recipes are deliberate). 258 quests.
- **Copper block for liveries:** a temporary recipe check found `minecraft:copper_block` only craftable from `minecraft:copper_ingot`, which a TFC world never yields, so the boiler liveries could not be made. The copper block recipe now takes `#c:ingots/copper` (`travelboy/recipes.js`). The same check found no recipe for vanilla furnaces, smokers or composters, so the pack text does not promise those work blocks on trains. Tested in game: 13/13 scripts with the check, 0 failed recipes; the check script is removed again.

- **Optimisation run (2026-12-06).** Measured with a temporary FPS logger in a fresh TFC world, fullscreen (2560x1440 framebuffer on the 4K 144 Hz screen), i9-9900K and RX 5700 XT, two fixed views (above the forest, inside it at ground level).
  - Baseline with the old settings, no shaders: about 95 FPS.
  - Settings: V-Sync off (it snapped frames to 72 on a 144 Hz screen), frame cap 140, entity shadows off, biome blend 1, particles decreased; Distant Horizons SSAO, anti-aliasing, DH clouds and plant models off, LOD radius 128 to 96 chunks; FPS Reducer idle delay 300 s (was 0). Result without shaders: about 350-400 FPS.
  - Mods taken from the consensus of six NeoForge 1.21.1 optimisation packs (Keo Optimized, Optimized fps, Rapid Optimization, Optimization, Create+, DH & Iris): Lithium, BadOptimizations, More Culling (with Cloth Config), Sodium Extra, Reese's Sodium Options, AsyncParticles, Optimized Block Entities, Faster Iris Shadow Mapper, Iris & Oculus Flywheel Compat, Achievements Optimizer. They load clean (0 failed recipes, no mixin failures); the gain is in CPU-bound places (bases, entities, Create), not the empty test views.
  - Visual Vibrance: shadow distance 80 at 1024, DH ambient occlusion off. With shaders: about 110 FPS before, 114-120 after. Shadows cost about 10%; floodfill light and shader clouds cost nothing measurable, so they stay.
  - Left out on purpose: C2ME, ScalableLux (alpha), Ixeris, TooManyRecipeViewers (would replace JEI; startup and memory only).
  - CurseForge ids for the 11 new jars are in `cf_ids.json` (8 exact file names; Reese's, AsyncParticles and OBE are the same versions, stored with '-' for '+').

- **Column prospecting** (`server_scripts/terraforma/prospecting.js`, registered in `main.js`): right-clicking with a TFC prospector's pick surveys a square column from the clicked block down to bedrock and lists every ore (`#c:ores`) with its count, depth range and grade, metal in brackets. Width by metal: copper 1x1, bronzes 3x3, wrought iron 5x5, steel 7x7, black steel 9x9, red and blue steel 11x11. One damage and a one-second cooldown per survey. Sneak + right-click keeps TFC's own scan. KubeJS 7 notes: `event.cancel()` ends the handler at once, so it runs last; `const` inside a loop body is a redeclaration error in Rhino; `BlockState.is` needs the explicit `is(net.minecraft.tags.TagKey)` overload. Tested in game: copper 1x1 and steel 7x7 find placed and natural ores at the right depths, the sneak scan gives TFC's message, survival use costs 1 durability. Quest "The Prospector's Pick" and the new Liber Coloni entry "Prospecting Down" explain it.

- **Quests for the pack's own changes to TFC** (262 quests): "Where You Start" (welcome: spawn climate picker, warmer south, Cold Sweat's first-day grace), "Surveying Down" (Aes: column prospecting), "A Wider Survey" (Ingenium: steel pick, 7x7), "Buckets That Pour" (Vapor: red or blue steel buckets place sources; Create pipes never do). Liber Coloni's Vanilla Item Swaps now mentions the copper block. Every other change was already in Liber Coloni (Starting Out, What's Different, Known Quirks) and in quests. Distant Horizons' "Chunky detected" chat warning on every join is off (`showModCompatibilityWarningsOnStartup = false`). Checked in game: quests load, new quest visible, 13/13 scripts, 0 failed recipes.

- **Graves: Corail Tombstone 9.5.6** (CurseForge 243707 / 8842741). Chosen over GraveStone Mod, Corpse and YIGD: the only maintained one with a named grave block, owner-only for a set time then public, recovery by sneaking or right-click, and Curios items put back in their slots. `tombstone-server.toml`: `decay_time = 60` (owner-only for 60 minutes, then anyone), its 12 enchantments, magic items, potions and enchanted grave keys off. `tombstone-common.toml`: `pvp_unlock_grave = false`, village sieges, grave guardians and holiday events off; no item loss (defaults). Tested in game: a death with 20 copper ingots, a steel pick, a bronze helmet, a torch in the offhand and a backpack in the Curios back slot left a grave reading "R.I.P. Player" with the date ("locked 60 min" in chat); sneaking at it put every item back, armour, offhand and the backpack in its Curios slot included, nothing lost or doubled (the backpack also shows as inventory slot 95, a mirror of the Curios back slot). A first recovery gives a one-time "gift" (grave dust); there is no config for it.
- **Travel: chapter Iter** (Province, 11 quests): boats, horses (saddle, Via Equina gaits), water flasks, sleeping bags, hand and animal carts, the charting map, the glider, a pointer to rail, and Viator. **Reliable Gliders 2.1.1** (CurseForge 1528600 / 9784098, MIT): its phantom membrane recipe is replaced by three wool cloth over a lumber frame with wool yarn and sticks (`terraforma/travel.js`), repaired with wool cloth. Tested: gliding works (about 4 blocks down for 13 forward). Liber Coloni: Starting Out, "Getting Around".
- **Chapter Agri** (Province, 117 quests): one quest per crop (35), fruit tree (11), berry bush (13), foraged plant (16) and meat or fish (40), each saying where to find it from the mods' own climate, worldgen and spawn data (`tools/quests/agri_data.json`), laid out as a grid by section, all leading (lines hidden) into Cornucopia: a blue steel scythe, a blue steel hoe and 32 compost. Left out as unobtainable in a TFC world: Farmer's Delight cabbage and onion, Caupona's walnut, wolfberry, fig and silphium, Beneath's Nether crops and mushrooms, Cold Sweat's soul sprout, and bear, big cat, fox, hyena and wolf meat (no animal drops them); made-from-meat cuts are left out too.
- **Quest layout** (`tools/quest_layout.py`, used by questgen for chapters with `layout`): Welcome, Lapidea, Aes, Ferrum, Agricultura, Popina, Ingenium, Vapor, Backpacks and Iter are laid out automatically (layered left to right, crossing-minimised, no line under a quest, side quests next to their parent); Tips is a circle around "About This Chapter". The Horreum, Millrace, Gradus, Aquaeductus and Railways chapters keep their hand-made layouts. Checked with rendered diagrams and in game: no crossings left in any of them.
- 390 quests in 17 chapters.

- **Terra Natalis 1.0.1** (sha256 6a9898be486c..., matches `_FINALS`): spawns only on gentle mainland landforms (`#terranatalis:spawn_landforms`), never on islands, preferring plains, valleys and rivers. The pack's `terranatalis-spawn-options.json` sets no landform or island keys, so the new defaults apply. Tested: a new Latium world spawned on tfc:rolling_hills at 1928 69 3208 (13.6 °C, 343 mm), the nearest ocean 364 blocks away; `/terranatalis climate` says "mainland" but `/terranatalis info` printed "island or coast", a reporting inconsistency sent to the Terra Natalis session. Liber Coloni and "Where You Start" say you start on gentle mainland. CurseForge: Terra Natalis is one of Travelboy22's own mods, so its file id goes in `own_ids.json` after upload; the draft bundles the jar.
- **Predators drop meat** (`kubejs/data/tfc/loot_table/entities/`): TFC's bears, big cats (tiger too), wolves, dire wolves, foxes and hyenas only dropped hide and bones although their meat items exist. Copies of TFC's tables add the meat (bears 6 to 12, big cats 5 to 10, dire wolf 4 to 8, wolf and hyena 2 to 5, fox 1 to 3, not when killed by another predator). Pigs drop Farmer's Delight ham half the time when killed with a knife. Tested: a black bear dropped 11 raw bear (dated), bones and its fur (Textile).
- **Spawn grace** (`server_scripts/terraforma/grace.js`): for a new player's first day (24000 ticks, counted while online) and two minutes after every respawn, land predators and night monsters within 48 blocks are removed; animals that only fight back (bison, boar, moose) and named animals are left alone. Tested: a wolf summoned next to the player vanished within two seconds, a bison stayed.
- **The Nether is reachable** (Beneath): obsidian forms from lava and water, a portal lit with flint and steel took the player to the Nether. Flint and steel now takes any `#c:ingots/iron` (vanilla iron ingots never appear in TFC). Lighting a portal with TFC's firestarter is not tested (the test bridge can't hold right-click).
- **Agri** now 141 quests: Nether plants (gleamflower and 10 mushrooms), the predator meats, and meats made with a knife (Firmalife bacon, Farmer's Delight bacon, cuts, slices, minced beef and ham), each saying how to get it.
- **Hidden from EMI** as unobtainable: Farmer's Delight cabbage and onion (seeds, crops, crates), Beneath's ghost pepper, Caupona's walnut, wolfberry and fig trees and silphium.
- Kitchen: Firmalife's ovens, mixing bowl and drying, the cast iron grill, TFC's pot and Caupona's stew pot already have quests (Agricultura, Lapidea, Popina).

- **Terra Natalis 1.0.2** (md5 46ea9036...): `/terranatalis info` and `climate` now say "mainland", "coastal land" or "mostly sea around" with the count (the 1.0.1 "island" line was a spot just under the 12-of-16 land line, not a stale result). Tested: the same world now reads "coastal land (11 of 16 points within 512 blocks are land)". Search unchanged.
- **Obsidian:** TFC's tool tiers map onto vanilla's (copper = stone, bronzes and wrought iron = iron, steel = diamond, black, blue and red steel = netherite), so a steel pickaxe or better mines obsidian. No mod in the pack places obsidian in world generation; it forms where water meets a lava source (TFC volcanoes, underground lava). Obsidian shards for knapping lie around volcanoes.

- **Volcanic obsidian** (`kubejs/data/terraforma/worldgen/`, `kubejs/data/tfc/tags/worldgen/placed_feature/feature/`): TFC put obsidian shards on volcano surfaces but no obsidian below. Obsidian `minecraft:ore` bodies now replace raw basalt, andesite, dacite and rhyolite in TFC's volcano landforms, through the same per-landform feature tags as the shards: `shield_volcanoes` and `stratovolcanoes` (4 per chunk, size 12, y 0 to 180), `cinder_cones` and `tuyas` (10 per chunk, size 20, near the vent via `tfc:volcano` min_easing 0.6). One placed feature per tag: a feature in two tags caused "Feature order cycle found" and crashed chunk generation on the first try. Tested in a new world: 57 obsidian blocks in one 32 x 31 x 32 slice under a shield volcano's basalt coast, none in the same slice under grassland. New chunks only. Liber Coloni: What's Different, "Obsidian and the Nether" and "Safe Arrival".
- **EMI world-gen viewers not added:** EMI Ores and JEI/REI/EMI WorldGen read only `minecraft:ore` features; TFC places all 52 of its veins with its own types, so neither shows TFC ores. Spec for a TFC-aware EMI plugin handed to the overseer (`tfc-emi-veins-spec.md` in the shared notes).

- **Firma Veins for EMI 1.0.0** (Travelboy22's ninth mod, built from `tfc-emi-veins-spec.md`; md5 f632e7f9...): every TFC ore vein as an EMI page (grades, host rocks, depth, rarity, biome groups, surface nuggets); R on an ore, U on a raw rock. Tested in the pack with KubeJS: "found 61 ore veins" (TFC 52, Firmalife 2, Beneath 7), 61 EMI pages, `/firmaveins list` prints all 61, 15/15 scripts, 0 failed recipes. Not tested: a dedicated server with a client joining. Liber Coloni: What's Different, Prospecting Down, "Ore Veins in EMI".

- **Firma Veins 1.0.1** (md5 cb730337...): vein pages name the dimension and biomes ("Where: Nether: 5 biomes" for Beneath's veins, which reach the Nether through a biome modifier, not a tag). Tested in the pack: 61 of 61 veins, the 7 Beneath veins in minecraft:the_nether (5 biomes), TFC and Firmalife veins in the Overworld. Network format version 2: server and client both need 1.0.1.

- **Firma: Civilization (Unofficial Port) 1.0.0** (`FirmaCivPort-1.0.0-neoforge-1.21.1.jar`, md5 179023e0..., bundles aleki's Nifty Ships 2.0.0 jar-in-jar; don't add Nifty Ships separately). Loads in the full pack with no errors of its own (two expected "skipping recipe alekiships:crafting/watercraft_frame_*" warnings: the port blanks them). In game: kayak summoned and ridden, sextant reads latitude. Pack config `firmacivport-server.toml`: `forceReducedDebugInfo=false` (the pack has Xaero's minimap with coordinates, so hiding F3 would do nothing) and `disableVanillaBoatFunctionality=false` (TFC boats keep working beside the new ones). Iter quests: canoe, kayak, rowboat, navigation, sloop, cannon; Liber Coloni travel page "Shipwrights". Not on CurseForge yet: bundled in the draft export until it is.

- **Chapter Infernum** (Province, 19 quests, `tools/quests/48_infernum.py`): the Nether. It is vanilla's `minecraft:the_nether` (five vanilla biome names) reworked by Beneath, whose TFC field guide chapter calls it "the Beneath"; the chapter and a new Liber Coloni page ("Nether or Beneath?") say both names mean the same place. Quests: obsidian (volcanoes, steel pick or cast in place), flint and steel, the portal (new FTB `dimension` task), Beneath's sacrifice (optional), juicer, pebbles, gleamflower, native gold, cursecoal, raw slime, Hellforge (21 hellbricks + 4 blackstone aqueducts), soul farming, soul clay, ancient altar, lost pages, tomes, Blaze Leviathan (new FTB `kill` task), end. Ghost peppers left out (hidden, no source). questgen gained `dimension` and `kill` task types and reads jar-in-jar item models. Tested in game: Beneath's sacrifice with seven copper anvils, a pig and a copper scythe opened a 6-block portal and consumed the anvils (the overworld around it turned to fire and netherrack); an obsidian frame lit with flint and steel took the player to the Nether; the portal quest completed on arrival.

- **Agri compacted and Cornucopia reward raised:** 12-column grid at 1.25 spacing (was 10 at 2.0). Cornucopia now gives a blue steel scythe, hoe, knife and bucket, 300 compost and 64 each of saltpeter, sylvite and guano. questgen writes FTB's reward `count` for more than one item, so 300 compost arrives as several stacks.
- **Iter boats section** (Firma: Civilization port): paddle, dugout canoe, waterproof hide, kayak and paddle, shipwright's scaffolding (6), copper bolts (24), oarlocks and oars, the rowboat, cargo and moorings, the sloop hull (flat scaffolding, 4 cleats), sails and rigging (small and medium sail, 8 rope coils, from the sloop construction data), anchor, the sloop, broadside, and the navigation instruments (compass, sextant, timepiece, barometer). Built boats are checkmarks, because they are built in the world, not crafted. The vanilla-iron ship part recipes of aleki's Nifty Ships (cleat, anchor, oarlock, cannon, cannonball) are removed in `travel.js` (the port smiths them on the TFC anvil), and the icon-only items and Nifty Ships' own cannon and scaffolding are hidden in EMI.
- **Steam Powered log noise fixed:** it ships no blockstate for its steam fluid block, so every start logged 32 "missing model for variant steampowered:steam#level=..." warnings. `kubejs/assets/steampowered/blockstates/steam.json` points every state at its existing model; the warnings are gone. Nothing changed in game (fluids are drawn by the fluid renderer).

- **Firma Fulcra 1.0.0** (`FirmaFulcra-1.0.0-neoforge-1.21.1.jar`, md5 9582370f..., Travelboy22, from `_FINALS/specs/tfc-supports-spec.md`): timber frames and braces, masonry columns, capitals and arches, wrought iron girders, steel trusses and shoes, Roman concrete (mix, barrel, bucket, formwork, vault). Loads in the full pack with no log lines of its own beyond the resource list. In game: girders raised two 4-high iron posts and spanned the 7-block gap between them. Its server config `fixSupportDirection` (default on) fixes TFC 4.2.16 treating support_up as downward reach in `Support.isSupported`, which the Support Indicator uses. Quests: Aes side line (timber frame, column and capital, arch) after `aes.supports`, Ferrum (girder), Ingenium (truss, concrete). Liber Coloni: "Mine Supports". Only TFC's woods and rocks so far (no AFC or Beneath variants).

- **Firma Fulcra 1.0.1** (md5 c7055595...): timber frames and braces in the 14 ArborFirmaCraft woods and Beneath crimson and warped (these don't burn); frames use the wood's sheet texture. In the pack: baobab posts and beam placed and spanned, crimson post placed, textures right. The Aes timber frame quest accepts all 36 woods.

- **Firma Fulcra 1.0.2** (md5 2f58b267...): frame braces removed at the user's request (they came from the spec, not the user). Timber frames are posts and beams only. Removed from the Aes timber frame quest and the Liber Coloni page; `firmafulcra:wood/frame_brace/*` no longer exists (checked in game, frames still give).

- **Firma Fulcra 1.0.3** (md5 31ae5e98...): Rubble Supports, like TerraFirmaGreg Modern's stone supports (asked for by the user): `firmafulcra:rock/rubble_support/<rock>` for the 21 TFC rocks, 3 loose or mossy rocks + chisel + 2 mortar = 8, build like TFC wood supports, hold 2/2/4, don't burn, cobble texture. Aes side quest `fulcra_rubble` (16 of any rock) after `aes.supports`; Liber Coloni "Mine Supports" lists it. Our KubeJS TFC 2.1.0 could also have done this (`support` block type, `support(...)` data); the user chose to have it in Firma Fulcra.

- **Firma Fulcra 1.0.4** (md5 3ec37994...): visual fixes only (stone joints where arches spring, truss shoe brackets, redrawn steel truss, full side textures on truss and girder). Checked in the pack: a 7-wide steel truss between two 6-high posts shows the new X panels.

- **Firma Fulcra 1.0.5** (md5 198649af...): formwork is an open mould that fills in 8 stages (block state `level` 0 to 8 replaces `filled`; nothing in the pack used it), steel trusses solid from inside. Checked in the pack: one Roman concrete bucket takes formwork from level 0 to level 8 (1000 mB).

- **Falling trees** (Panda's Falling Trees 0.14.0 + PandaLib 0.6.2, both CurseForge-linked): felled trees topple over with sound, as in TerraFirmaGreg Modern. Two things needed fixing, both in `kubejs/startup_scripts/terraforma/falling_trees.js`:
  1. TFC 4.2 fells trees itself (`AxeLoggingHelper`, cancels the break and destroys all logs), so Falling Trees never saw the break: the script cancels TFC's `LoggingEvent`.
  2. Falling Trees ignores `config/fallingtrees/common.json` (PandaLib writes the loaded values into new objects behind Falling Trees' `static final` config fields; the live config stays at its defaults, measured: disable=false mult=0.5). Its default chop slowdown made a big tree's log 9x slower (copper axe, TFC oak/AFC gum arabic: 823 ticks = 41 s, a lone log 92 ticks). The script sets the settings on the live objects at startup, server start and client join: slowdown 0.125 per log (max 16, so at most 3x: 275 ticks measured), only axes fell, trees up to 512 logs / leaves radius 25, Beneath crimson and warped trees.
  Debug probe `zz_break_speed_probe.js` (kept: logs break speed, mining timeline and per-tick progress with the live Falling Trees setting).
- **Test bridge gap fixed upstream** (bridge 0.2.1): mining in survival (mc_mine, mc_hold attack) works after the minecraft MCP server restarts; this session still has the old tools.

- **Mouse Tweaks 2.26.1** (client only, CurseForge 60089/5637846), asked for by the user: hold Shift and drag over items to move each to the other inventory; also right-drag and scroll-wheel moving. Default config. Loads with no errors in the pack.

- **River-driven water wheels** (asked for by the user: hooking a wheel to a river must be enough, waterfalls are rare in TFC):
  - Create's own wheels already do it: tested in a real TFC river (`tfc:fluid/river_water`, flow=nw), small wheel 8 / -8 RPM on either axis, large wheel 4 RPM, with water only under them. The wheel must touch the water.
  - Create: Millrace got an optional river mode (Millrace session, jar md5 ef4fc7c7..., version still 1.0.0): `kubejs/data/terraforma/millrace/settings/river_mode.json` sets `spin.bottom_flow_spins` for this pack only. Tested in a real TFC river: a 7x7 with its hub 3 blocks above the surface reads Bottom 5/5, Flow 5, 2.67 RPM (full speed). One block higher (bottom edge above the water) it does not turn. Quests and Liber Coloni now describe the river rule. Bearing wheels in a river not tested.

- **VR (Vivecraft) check, no headset** (asked for by the user): a copy of the instance with Vivecraft 1.21.1-1.3.15-neoforge + ViveCraft Compat 1.21-1.5.1 (+ Customizable Player Models, its dependency). Loads with no errors; Vivecraft applies its Sodium and Iris fixes and skips only mixins for mods we don't have (Epic Fight, OptiFine). The pack plays normally with Vivecraft installed and VR off (shaders on). VR on with Vivecraft's simulated headset (NULLVR): VR mode starts ("calibrate your height"), no crash or errors; the mirror view stayed black, but a control instance with only NeoForge + Vivecraft shows the same black view in the test window, so that is the headset simulation, not the pack. One warning: Vivecraft copies Cold Sweat's chameleon armour render layer for the VR player model "with Object.copy, this could cause issues" (cosmetic). Distant Horizons made no difference. Not verified: real headset visuals, Distant Horizons and shaders in a real headset. Vivecraft is not added to the pack; the test copies are in D:/atlauncher/claude-trash.

- **Vivecraft in the pack** (user: "obviously off by default"): Vivecraft 1.21.1-1.3.15-neoforge, ViveCraft Compat 1.21-1.5.1 and Customizable Player Models 1.21v0.6.27a (its dependency), all CurseForge-linked. Vivecraft's own default is VR off (`vrEnabled: false`), so no config is shipped and players' own VR settings are never overwritten. Tested: the pack loads and plays normally with them installed.

- **Touching water wheels in rivers fixed** (user: two wheels side by side in a river stop): TFC river water is always `falling=true`, so TFC's waterfall rule bent its flow straight down (0.16, -0.99, 0) whenever a solid block sat on the neighbouring water: a second wheel, a bank, a stone. Create's wheels then got no push. Create: Millrace (md5 3be220d8..., still 1.0.0) adds `spin.river_ignores_waterfall_push`, on in `river_mode.json`: wheels read the river's sideways current, real waterfalls keep their push. Debug command `/wwprobe <pos>` (`zz_waterwheel_probe.js`, kept).
- **Every water wheel tested in a TFC river** (2026-12-07): Create small 8 RPM (alone, touching on the axle or side by side, beside stone), Create large 4 RPM (alone, touching on the axle, beside stone), Millrace 7x7 2.67 / 9x9 2 / 11x11 1.6 RPM at full stress (two touching 7x7s, a 9x9 between stone banks), Millrace bearing with a 3x3 plank wheel 4 RPM (also beside stone), TFC oak and AFC teak wheels turning, not obstructed. Placed by command, not by hand.
- **Create: Millrace 1.0.1** (md5 429a27d8..., replaces the river-fix 1.0.0 build 3be220d8): same code; new version number, changelog and one handbook line about river mode. Both river settings stay on in `river_mode.json` (the mod defaults them off).

## 2026-12-07: Vanilla Railways renamed Traveler's Railways
- CurseForge rejected the name, so the user renamed the mod: **Traveler's Railways 1.6.0** (mod id `travelersrailways`, md5 0dc430f9...) replaces Vanilla Railways 1.5.0; every id moved from `vanillarailways:` to `travelersrailways:`. Earlier entries in this log use the new name too.
- Moved over: the pack's recipe overrides (locomotive, train controls, schedule), the railways quest chapter and Iter quests, Liber Coloni and the site, lang, MODS.md, README, modlist, export and credits tools, the CurseForge description, changelog and screenshot name. The old configs held only defaults, so nothing was carried over; they are in claude-trash. Still bundled in the export until the 1.6.0 file is uploaded to CurseForge (project 1855107).
- Tested: 0 failed recipes, the three overridden recipes exist under the new ids, `/travelersrailways` is registered, the Railway Handbook opens ("Traveler's Railways"), and the quest chapter shows all 12 quests with their items.

## 2026-12-10: the user's wishlist, first pass
- **New mods** (Modrinth unless noted; all load with no errors of their own):
  - FTB Chunks 2101.1.24 and FTB Ultimine 2101.1.16, from FTB's Maven (maven.ftb.dev, SHA-1 checked). 2101.1.24 fits our FTB Library 2101.1.40; 2101.1.25 needs 2101.1.41. FTB Chunks' minimap and map are off (Xaero's are the pack's maps).
  - Simple Voice Chat 2.6.22, What Are They Up To 1.2.7 (+CoroUtil), ItemPhysic Lite 1.6.13 (+CreativeCore), BetterF3 11.0.3 (Cloth Config was already in), SeasonHUD 2.0.12 (TFC seasons under Xaero's minimap), Custom Window Title 1.4.1, More Darkness 2.0.1 (+YACL), Fowl Play 1.2.4 (+SmartBrainLib), EMI++ 2.1.0 (beta).
- **Configs:** Ultimine `max_blocks` 8. Carry On: one mob at a time, at most 1x1 blocks (chickens, rabbits, ducks, cats, dogs, piglets; not sheep, cows or horses), hostile mobs already off. Window title "TerraFormaRoma". Xaero's minimap: game time under the map; radar colours dropped items aqua, hostile mobs red, TFC predators orange (TerraFirmaGreg's list of 15), passive animals yellow, tamed green.
- **Keybinds** (`tools/keybind_defaults.py` now adds keys new mods bring): FTB Chunks claim manager on `;`, its map and waypoint keys unbound (map was M, Xaero's). Voice Chat: push to talk Caps Lock, menu on `'` (was V, TFC place block), mute/disable/hide/group unbound (were M/N/H/G).
- **Fowl Play in TFC:** its spawn tags use `c:` biome tags TFC doesn't set, so no birds spawned. `kubejs/data/fowlplay/tags/worldgen/biome/` adds TFC biomes: songbirds on land, crows/ravens/hawks also glaciated land, ducks and geese on rivers, lakes and marshes, gulls on shores, no penguins. Tested: 28 birds within 160 blocks after 25 s.
- **EMI++ stack groups:** 219 groups in `config/emixx/stack_groups/` (generated from the jars): each item family that varies only by wood, rock or metal is one expandable entry ("Leaves (all woods)", "Axe Head (all metals)"). 4,953 items folded in; the list goes from 15,537 to 10,893 entries. Selectors need EMI's `item:` prefix.
- **Recipes and worldgen:** Firmalife drying mat from 3 leafy or winged kelp across the middle row (`convenience.js`). Wild crops twice as common: all 29 TFC wild crop patches at rarity 45 instead of 90 (new chunks only).
- **Quests:** every quest has a reward (`tools/quest_rewards.py`, applied by questgen; FTB choice rewards with embedded tables for "16 of any log", lumber and gems). The Dis Pater icon pointed at `beneath:hellforge`, a block with no item: now hellbricks, and questgen's item check no longer accepts block names without an item. The wool quest names sheep, alpacas and musk oxen, taming and shears, and asks for raw wool first.
- **Falling trees vanishing mid-fall:** the tree entity's box is its base block and Falling Trees doesn't widen it, so the game culled the whole tree once the base left the screen. `falling_trees.js` sets `noCulling` on falling trees. Not seen in game yet (no natural tree to fell in the test world).
- Found already in the pack: Carry On, a TFC fishing net (TerraFirmaThings). Not available for 1.21.1: Sacks 'n Such, wooden flippers, a Cold Sweat "temperature on Shift" readout.
- Seen once: leaving a world and rejoining in the same session hung on world load (render thread waiting in doWorldLoad, server idle); a fresh launch joined normally.

## 2026-12-10: wishlist follow-ups
- **Carry On:** sheep, cows, goats and pigs can be carried (at most 1 wide, 1.5 tall), not horses, donkeys or mules (also forbidden by id). One mob at a time.
- **AFC trees fall:** ArborFirmaCraft logs and leaves are not in `#minecraft:logs`/`#minecraft:leaves`, so Falling Trees ignored them, and with TFC's felling cancelled an AFC tree lost only the chopped log (seen on an araucaria). `falling_trees.js` whitelists every AFC log, wood, stripped log/wood (152) and leaves (59) block. Tested: an araucaria now falls whole. The culling fix uses `String(entity.getType())` (the first version logged a harmless error).
- **Fowl Play lag:** birds test every nearby dropped item against their food tags each tick, rebuilding the ingredient each time; crows, ravens, pigeons and gulls used `#c:foods`, which TFC fills with hundreds of foods. With felled-tree drops around, the server ran 100+ ms per tick. `kubejs/data/fowlplay/tags/item/*_food.json` now replace the bird foods with short TFC lists (seeds, grain, berries, fish, raw meat, eggs), and `fowlplay.json5` halves the spawn caps (birds 10, ambient 8). Server back to ~18 ms per tick.
- **Rejoin hang explained:** it happens when leaving a world while a resource-reload overlay (F3+T) is still up; the next world load waits for an overlay that never clears. Waiting a minute after F3+T, rejoin works. Not a pack bug.
- **Title screen:** `kubejs/assets/minecraft/textures/gui/title/minecraft.png` ("TERRA·FORMA·ROMA", Castellar, gold) and `edition.png` ("PROVINCIA ROMANA"), a panorama of a TFC river with a Millrace 7x7, Gradus black steel shaft, Firma Fulcra marble aqueduct (columns, capitals, arches, TFC aqueduct), Aquaeductus noria and a Firma: Civilization kayak (`background/panorama_0..5.png`, 1024x1024 at FOV 90), and 44 Roman splash texts. The Mojang loading screen and the version text are code, not textures (needs FancyMenu/Drippy if wanted).
- **Six mods briefed to the Overseer** for their own sessions (notes folder, `terraformaroma-mod-briefs-2026-12-10.md`): TFC mailbox (fork of Mighty Mail if its license allows), salting, Sacks 'N Such 1.21.1 port, Cold Sweat temperature HUD (TFG's is TFG Ambiental inside TFG-Core, not a separate mod), wooden flippers, Roman medicine.
- **Create: Millrace 1.0.2** (md5 42ce9fb4..., rebuilt with a goggles fix for Picky Wheels; replaces 1.0.1): adds `compat.followPickyWheels` for Create Picky Wheels. The pack has no Picky Wheels, so nothing changes; the river settings stay on.
- **TFC: Creepy-crawlies (Unofficial Port) 1.0.0** (Travelboy22's MIT port of RTCornejo's mod, md5 45966c4c...): worm stick, worms, bees and a hand net (small fishing bait, `#tfc:small_fishing_bait`). Bundled like the Firma: Civilization port. Optional Aes side quest "Worms and Bees" after "Rope and Nets". Not yet tested in the pack (client slots busy).
- **Firma Fulcra 1.0.6** (md5 4752d47f..., replaces 1.0.5): modpacks can define their own supports (KubeJS `FirmaFulcraEvents.registerSupports` or `config/firmafulcra/supports/*.json`). The pack defines none; existing supports unchanged.
- **Firma Nets 1.0.0** (Travelboy22, MIT, md5 a87f4c2c..., rebuilt: cast net also in fresh and river water, animated nets): a Set Net placed under water and a Cast Net thrown into water, catching TFC fish by water type, climate, season and depth (catch tables `data/<ns>/tfc_catch/*.json`, shared format with Hands-On TFC Fishing). Optional Aes side quest "Nets for Fish" after "Rope and Nets". TerraFirmaThings' own net is still on (turning it off is the user's call). Not yet tested in the pack.
- **Hands-On TerraFirmaCraft 1.0.0** (Travelboy22, MIT fork of Pocky's Hands-On Fishing, md5 11ee2d7e...) + **Diegesis 1.0.0-beta.23** (Pocky, CurseForge 1790227/10180034): 24 TFC blocks become in-world stations (quern, anvil, knapping, barrel, firepit, forge with bellows, crucible, loom, scraping, sluice and more); sneak + use still opens TFC's screen. Uses TFC's own recipes, so the pack's KubeJS changes stay. Not yet tested in the pack.
- **In-game check (2026-12-10, TFC world):** no errors from the new mods, 0 failed recipes. Firma: Civilization 1.0.1: sneak-use with an empty hand took the pot off a fire pit, no hull message. Set Net, Cast Net, Worm Stick and the copper Sledgehammer exist and their recipes load. Mining works with Hands-On TerraFirmaCraft on. Not confirmed: Hands-On's in-world quern (the test bridge's right-click on a quern with a handstone or grain passed without effect; the Hands-On session will check how a click must aim). In a flat test world nothing could be mined (break speed 0) with or without Hands-On; TFC worlds are fine.
- **Hands-On TFC Fishing 1.0.0** (Travelboy22, MIT, based on Pocky's Hands-On Fishing, md5 0cc70e1b...): build-your-rod fishing on TFC's own fish by climate, water and season; TFC rods keep working. Uses Diegesis (already in). Loads with no errors; it and Firma Nets each load the same 21 shared catch entries (no duplicates). Creepy-crawlies worms and bees work as bait. Quest lapidea.side_fishing still valid; the in-game guide is its Angler's Journal.
- **Firma Veins for EMI 1.0.2** (md5 57a92eea..., replaces 1.0.1): Beneath's ore veins stay visible with show_rock_veins = false (ores also recognised by id). Defaults unchanged.
- **Traveler's Railways 1.6.2** (sha1 46ddc955..., replaces 1.6.0): curve section under the crosshair is outlined; sneak-left-click breaks a whole curve; sneak-right-click a gap with a rail cuts the curve to branch off; fixed a click breaking the neighbouring section. No config or KubeJS changes.
- **Firma Nets 1.0.1** (md5 94199739..., replaces the 1.0.0 builds): same content as the last 1.0.0 rebuild (cast net in fresh and river water, animated nets), with the patch version.
- **TFC: Creepy-crawlies (Unofficial Port) 1.0.1** (md5 d5970f80..., replaces 1.0.0): the worm stick's rain bonus works (30% in rain, not snow). Ids, tags and recipes unchanged.
- **Create: Millrace 1.0.3** (md5 6b2394d4..., replaces 1.0.2): right-clicking a wheel or bearing with too few items for an upgrade no longer places the held block against it. River settings unchanged.
- **Firma Fulcra 1.0.7** (md5 b9673b11..., replaces 1.0.6): crafting rubble supports keeps the chisel (1 durability). New layout rock, chisel, rock / mortar, rock, mortar; the pack has no recipe override for it. The Aes rubble quest text now says the chisel is kept.
- **Hands-On TerraFirmaCraft 1.0.1** (md5 099f875f..., replaces 1.0.0): firestarter, torch, bucket, jug and mold in hand get TFC's own use again; logs stay in the fire; several item-drawing and slot fixes; a sheet of paper beside each station opens TFC's usual screen. Liber Coloni quern page mentions the paper.
- **Hands-On TFC Fishing 1.1.0** (md5 7fc7571a..., replaces 1.0.0, at the user's request): era-accurate Roman tackle: a pole with the line tied to its tip and a cork float; poles from twigs, bound with jute fibre, seasoned lumber; bone or forged hooks. Reels, spoons and extra lines and floats removed; the pack referenced none of them. Fixes to the float at banks, the 6-block line, off-season bites.
- Debug command `/trfindtree` and `/trrow` (`zz_find_tree_probe.js`, kept).
- **Sacks 'N Such 1.3.0-beta.2** (2026-12-11; the existing community NeoForge port by syntaxHighlight, original by Traister101, MIT; CurseForge 1666340 / file 8828545, sha1 6c6caf55..., a CurseForge reference, not bundled). Loads in the full pack with no errors from sns or its bundled esc. No recipe in the other jars has the same pattern. Ore and seeds picked up into the ore sack and basket in a TFC world. New optional quest chapter "Sacks 'N Such" (opera group, 11 quests). Liber Coloni Carts and Carrying has two new pages. At the user's request, the eight sns containers are in Sophisticated Backpacks' disallowedItems (sophisticatedbackpacks-server.toml, now synced); tested: a burlap sack is refused by shift-click and by placing, straw still goes in.
- **Firma Salting 1.0.0** (2026-12-11, Travelboy22, md5 24927c32..., bundled): salting tubs and the Salt-Cured food trait (0.25x decay, replaces TFC Salted). The pack's KubeJS doesn't touch tfc:crafting/salting. Aes side quest 'Salt-Cured' (any salting tub) and a Liber Coloni page under Farm and Cellar.
- **Firma Fins 1.0.0** (2026-12-11, Travelboy22, md5 18ecdc20..., bundled): wooden flippers per wood (TFC, AFC, Beneath), worn in the boots slot or a new Curios feet slot the mod adds. Iter quest 'Wooden Flippers' (any #firmafins:flippers) and a Liber Coloni page under Roads, Carts and Travel.
- Tested Firma Salting and Firma Fins in the full pack (TFC world, 2026-12-11): no errors from either. 4 raw cod + 4 salt in an oak tub, Seal: food Preserved while sealed; after /time add 41000 all 4 Salt-Cured, 2 salt used. The cure ended 39,984 ticks after sealing: exactly 48 TFC hours, since the pack's TFC day is about 20,000 ticks (833 per hour); 'two days' in the texts is right. Oak flippers in the boots slot: land speed 0.10 -> 0.085; Curios feet slot registered. Swimming speed not tested here.
- **Temperature Trend 1.0.0** (2026-12-11, Travelboy22, md5 66171a8a..., client only, bundled): warming/cooling arrow in Cold Sweat's body gauge; Shift shows 'now -> soon'. Tested in the full pack: after /temp set @s 60 the gauge showed a double down arrow and the readout '45 -> 0' (checked with readout.mode ALWAYS, set back to SHIFT); no overlap with SeasonHUD (top left) or Xaero. Lapidea temperature quest and Liber Coloni 'Staying Warm' explain it.
- **Firma Medica 1.0.0** (2026-12-11, Travelboy22, md5 e8357941..., bundled): Roman herbs and remedies (willow bark, mint, lavender, draughts, oils, salve, poultice, unguentarium). Agricultura side row 'Medicina' (willow bark, salve or poultice, unguentarium with 2 myrrh + 2 frankincense as reward since they only come from chests, theriac resins) and a Liber Coloni page under Farm and Cellar. Tested in the full pack (TFC world): no errors from firmamedica; a copper knife on a willow log gave 2 willow bark and stripped the log.
- **Firma Post 1.0.0** (2026-12-11, Travelboy22, MIT fork of MrCrayfish's Mighty Mail, md5 7f19ef82..., bundled): wooden and Roman stone mailboxes and post boxes, letters and parcels. Iter quest 'Cursus Publicus' (any mailbox and post box) and a Liber Coloni page under Roads, Carts and Travel. Tested in the full pack (TFC world): no errors from firmapost; a granite Roman post box listed an oak mailbox, and a letter (paper in the side slot) was delivered at once. Jar replaced the same day (md5 00304835...): the send button stays grey with a tooltip saying what is missing; texts say the paper slot is below the button.
- **Traveler's Railways 1.6.3** (2026-12-11, sha1 13a6cb7c..., replaces 1.6.2): on a server, a passenger logging out of a coach now gets off first instead of taking the car out of the train. Same ids, configs and recipes.
- **e4mc 6.2.3-neoforge** (2026-12-11, at the user's request; vgskye, MIT, Modrinth HXD8kS5O, sha1 7127478b...): Open to LAN gives a public address others can join. CurseForge 849519 / file 9030241 (from the Overseer, size matches), referenced, not bundled; CurseForge tags it client only, so leave it out of any server pack. Draft export: 139 references, nothing missing. Loaded in game 2026-12-11: fine without Krypton FNP (see next line).
- 2026-12-11: Krypton FNP removed. Its login cipher @Redirect clashes with e4mc's, and with both installed no world opens ("Failed to connect to the server"). User chose to keep e4mc.
- **e4mc Krypton Compat 1.0.0** (2026-12-11; own mod, MIT, bundled in overrides; md5 905e4b55, sha1 a718c343): Krypton FNP is back. The compat mod fixes the shared `Crypt.getCipher` redirect in `ServerLoginPacketListenerImpl.handleKey` and a relay-join "inflate data is bad" bug. MixinSquared 0.3.9 is bundled jar-in-jar. Spec: `_FINALS/specs/e4mc-krypton-compat.md`. In this instance a new TFC world loaded with e4mc, Krypton and the compat mod, with no @Redirect conflict in the log. The compat session tested relay, LAN and server joins in dev; a friend joining this pack over the relay is untested. Needed on client and server.
- **Hands-On TerraFirmaCraft 1.0.11** (2026-12-11, replaces 1.0.10; md5 940a4dab): the count on a carried stack at any station no longer has its grey shadow drawn over the white number (optional client mixin). Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.61** (2026-12-13, replaces 1.0.60; md5 875029ff): knapped pieces go straight to the inventory and the refilled slab takes knocks at once; firepit, grill and pot open the hands-on view with a firestarter or tool in hand (Shift + firestarter lights them). No config changes. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.60** (2026-12-13, replaces 1.0.59; md5 d16f036a): the crucible's contents box moves forward under a blast furnace so it shows whole. No config changes.
- **Hands-On TerraFirmaCraft 1.0.59** (2026-12-13, replaces 1.0.58; md5 a01ba308): the blast furnace, forge, crucible and firebox open their hands-on view whatever is in hand; Shift + firestarter still lights them. No config changes; no quest or guide text describes lighting these. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.58** (2026-12-13, replaces 1.0.57; md5 f254ad52): each thermometer uses its own TFC screen's layout. No config changes. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.57** (2026-12-13, replaces 1.0.56; md5 2644a614): the thermometers read the server's heat, so they match TFC's screens. No config changes. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.56** (2026-12-13, replaces 1.0.55; md5 915919ce): the blast furnace's bellows button and thermometer are at the front, and upright thermometers are the right way up. No config changes. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.55** (2026-12-13, replaces 1.0.54; md5 a640b236): the firebox view faces the front, with the flat bellows button and the thermometer. No config changes. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.54** (2026-12-12, replaces 1.0.53; md5 a3a45eab): the crucible contents box's scroll handle can be dragged. No config changes. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.53** (2026-12-12, replaces 1.0.52; md5 4f9005b0): the crucible view's contents box is bigger and tilted toward the player. No config changes. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.52** (2026-12-12, replaces 1.0.51; md5 35cc993b): the sewing table and scribing table stations are removed (both keys dropped from the instance's handson_tfc-server.toml), the forge thermometer sits by the bellows, and the crucible view is reworked. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.51** (2026-12-12, replaces 1.0.50; md5 cb88cdfa; client-side only): the large vessel's lid rests clear of the mouth. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.50** (2026-12-12, replaces 1.0.49; md5 8d7b521a; client-side only): closing the salad view no longer leaves the hotbar and chat shifted. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.49** (2026-12-12, replaces 1.0.47; 1.0.48 never sent; md5 ec626435; client-side only): half see-through salad outlines, and the salad view closes at once. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.47** (2026-12-12, replaces 1.0.46; md5 8f2f8dce; client-side only): the salad view uses TFC's placed bowl. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.46** (2026-12-12, replaces 1.0.45; md5 9b212855; client-side only): the salad bowl view has a new layout. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.45** (2026-12-12, replaces 1.0.44; md5 5213a7c9): the loom and scraping stations are removed (loom and scraping keys dropped from the instance's handson_tfc-server.toml), the keg lid rests further off, and the vessel lid hops on and off like the barrel's. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.44** (2026-12-12, replaces 1.0.43; md5 b46583a7): the crate station is removed (crate key dropped from the instance's handson_tfc-server.toml), and the powderkeg lid props on top like the barrel's. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.43** (2026-12-12, replaces 1.0.42; md5 a8aa9dfd; client-side only): the gold pan turns either way. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.42** (2026-12-12, replaces 1.0.41; md5 d449b3c9): the log pile station is removed (log_pile key dropped from the instance's handson_tfc-server.toml; the pack ships no copy), the crate loses its TFC paper, nest box places move nearer the middle, vessels and kegs show their real lids, and the forge paper and bellows button moved. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.41** (2026-12-12, replaces 1.0.40; md5 17e890c4; client-side only): the forge view's extra places run along the bottom, the view stays clear of a full inventory drawer, and the bellows button lies on the real bellows. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.40** (2026-12-12, replaces 1.0.39; md5 d07f1f93; client-side only): the forge view is laid out like TFC's screen, the bellows button is flat and clickable, and the handle no longer vanishes. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.39** (2026-12-12, replaces 1.0.38; md5 e08f0b2f; client-side only): the pot's crossbar and handle are hidden while its view is open. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.38** (2026-12-12, replaces 1.0.37; md5 c0d1c9ab; client-side only): pot contents sit on their own five places, and TFC's red box no longer shows on the grill and quern. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.37** (2026-12-12, replaces 1.0.36; md5 472fa0a2; client-side only): the grill and pot views get the log pile and thermometer, and grill items face the player without flicker. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.36** (2026-12-12, replaces 1.0.35; md5 4417f63f; client-side only): the firepit view gets TFC's thermometer, and hovering the flames shows the heat. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.35** (2026-12-12, replaces 1.0.34; md5 107830af; client-side only): lower firepit flames, and cooking food stands at the front of the fire. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.34** (2026-12-12, replaces 1.0.33; md5 2caf4e7c; client-side only): firepit logs roll and fall even when all the logs are one wood. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.33** (2026-12-12, replaces 1.0.32; md5 b17c3a1f): firepit log animations no longer jump during game stalls; shift-clicking into the firepit, grill or pot view puts items where TFC accepts them. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.32** (2026-12-12, replaces 1.0.31; md5 07319a72): food that finishes cooking on the firepit hops from the fire onto its stone, in the view and in the world. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.31** (2026-12-12, replaces 1.0.30; md5 317c03fe): finished firepit food animates again inside the view and still lies on the stones in the world. Not loaded in game here.
- **Firma Nets 1.8.1** (2026-12-12, replaces 1.8.0; md5 b7b90861, no md5 sent by the mod session): punching while a set net's first end is picked cancels it (new client-to-server packet firmanets:clear_net_start, so server and clients both need 1.8.1). Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.30** (2026-12-12, replaces 1.0.29; md5 44044893): the firepit's finished food lies on the ring stones in the world, not just inside the view. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.29** (2026-12-12, replaces 1.0.28; md5 abd35a7b): firepit burning log sits in the middle of the pit, logs roll down the pile, and the next log tumbles into the fire. Not loaded in game here.
- **Firma Nets 1.8.0** (2026-12-12, replaces 1.7.0; md5 7a91ddcc): river nets across the current (or slanted up to 45 degrees) catch in full, along the current a quarter (server config set_net.alongCurrentMultiplier 0.25); nets can't be strung through other nets; clicking an existing net says so. Nets quest adds the river tip. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.28** (2026-12-12, replaces 1.0.27; md5 5b433a1c): firepit shows a log burning in the fire while lit, all three waiting logs on the pile, and the placed log floating in front again. Not loaded in game here.
- **Firma Nets 1.7.0** (2026-12-12, replaces 1.6.0; md5 293587af): a piece of set net is one layer high unless the far end is picked higher (up to 3); touching nets join into one net of any shape, up to 64 blocks (server config set_net.maxNetBlocks). Existing nets load unchanged. Nets quest updated. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.27** (2026-12-12, replaces 1.0.26; md5 4e4d8ea9): logs go onto the firepit's top waiting log instead of a floating one. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.26** (2026-12-12, replaces 1.0.24, 1.0.25 never sent; md5 3a34274a): firepit always viewed from the same side, all three waiting logs in their own wood, bark drawn at a finer even scale. Not loaded in game here.
- **Firma Nets 1.6.0** (2026-12-12, replaces 1.5.0; md5 62460aa8): set nets strung end to end join into one; each block catches 2 fish a day in fresh water, 1 in salt water, depth no longer slows a net; Set Nets stack to 32 (TFC item_size large, light). New server config set_net.saltWaterMultiplier (0.5). No old config in the instance and no KubeJS size tweak to drop. Nets quest no longer says depth matters. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.24** (2026-12-12, replaces 1.0.23; md5 17ca79a2): firepit waiting logs lean on the other side of the pit, show their own wood and never look lit; the log on the fuel place floats as an item. Not loaded in game here.
- **Firma Nets 1.5.0** (2026-12-12, replaces 1.4.0; md5 0cf0fc3b): Set Nets stack to 16 with no item durability; wear lives on the placed net, and taking it down returns one Set Net per block less one per 64 catches of wear. One-block nets face the player; placement preview is a thin panel. Crafting-grid mending now only for the cast net (no pack text mentioned mending). Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.23** (2026-12-12, replaces 1.0.22; md5 3696ba9f): firepit shows only the burning log in the fire, waiting logs lean on the stones beside it, and output places sit on the ring. Not loaded in game here.
- **Firma Nets 1.4.0** (2026-12-12, replaces 1.3.0; md5 cfc27675): set nets catch about 2 fish per block per in-game day, and stringing a net uses one Set Net per block. The instance's stale config/firmanets-server.toml (1.0.x defaults, not shipped in the pack) moved to claude-trash/old-configs so the new defaults apply. Nets quest mentions one set net per block. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.22** (2026-12-12, replaces 1.0.21; md5 3916aa58): right-clicking a barrel with a bucket, jug or other fluid container fills or empties it the TFC way instead of opening the barrel view. Not loaded in game here.
- **Firma: Civilization (Unofficial Port) 1.0.2** (2026-12-12, replaces 1.0.1; md5 11f9bed6): the sloop's anchor windlass crank can be clicked, and an open large vessel in a rowboat shows its own floor instead of the seat plank. Not loaded in game here.
- **Firma Nets 1.3.0** (2026-12-12, replaces 1.2.0; md5 883c7e4b): set nets hang as tall as the water allows (up to 3, with water above), catch live fish swimming into them on top of the timed catch, and show the catch in the mesh. New server config set_net.maxHeight (3) and entity tag #firmanets:set_net_catchable. Nets quest updated. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.21** (2026-12-12, replaces 1.0.20; md5 85f178a5): the barrel station uses TFC's own lid in each wood, swinging on and off, and the bucket places sit higher. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.20** (2026-12-12, replaces 1.0.19; md5 eb021124): knapping clicks always hit the square under the cursor, click-and-drag knocks off several squares, and the view is more top-down. Not loaded in game here.
- **Firma Nets 1.2.0** (2026-12-12, replaces 1.1.1; md5 24cce120): cast net: dashed moving aim arc with a line down to where the net settles, caught fish show inside the net, and using it again reels it back with the fish. Nets quest adds the reel-in. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.19** (2026-12-12, replaces 1.0.18; md5 c17a0235): stone anvil items no longer land in the wrong place depending on the side you use it from. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.18** (2026-12-12, replaces 1.0.17; md5 00186b8a): stone anvils get their own view (new station handson_tfc:rock_anvil, same "anvil" config switch); metal anvils unchanged. Not loaded in game here.
- **Firma Nets 1.1.1** (2026-12-12, replaces 1.1.0; md5 93da0eec): shorter action-bar messages (about 50 characters at most). Behaviour unchanged. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.17** (2026-12-12, replaces 1.0.16; md5 3b8d9b8d): anvil look only: slot pictures upright and spaced apart, flux sits where it is clicked, work bar a little higher. Not loaded in game here.
- **Firma Nets 1.1.0** (2026-12-12, replaces 1.0.1; md5 837eb8c4): rewrite: set nets are strung in a straight line between two ends (one net, one catch); the cast net shows an aim arc while winding up. 1.0.x nets load as one-block nets. New server config set_net.maxLength (16) and set_net.sameNetCrowding (0.25). The pack's KubeJS never touched the set_net loot table. Nets quest text updated. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.16** (2026-12-12, replaces 1.0.15; md5 362bf3bd): anvil fixes: the second (weld) ingot can be taken off again, and the weld button is TFC's own, on the horn tip. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.15** (2026-12-12, replaces 1.0.14; md5 9826753c): anvil look only: the book tilts toward the player, the flux sits off the ingots, and the hammer is mirrored. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.14** (2026-12-12, replaces 1.0.13; md5 e968b19b): anvil layout only: the work bar sits clear of the buttons and the plan book tilts toward the player. Not loaded in game here.
- **Firma Fins 1.1.1** (2026-12-12, replaces 1.1.0; md5 446cd214): new footstep sounds only: a wet slap on stone, tiles and wood, a soft flap on dirt and sand (sound event step.clack renamed step.flap). Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.13** (2026-12-12, replaces 1.0.11, skipping 1.0.12; md5 397fee21): the anvil hammer lies clear of the flux (optional client mixin) and the anvil work bar sits higher. Not loaded in game here.
- **Firma Salting 1.1.0 rebuild** (2026-12-12, same filename; md5 11ff3db5, was 6b4112be): the salt barrel has a lid; food is Salt-Packed only while the barrel is sealed (button, or sneak-use with an empty hand), and opening unpacks it. Salt Barrel quest and Liber Coloni page now mention sealing. Not loaded in game here.
- **Firma Salting 1.1.0** (2026-12-11, replaces 1.0.1; md5 6b4112be): Salt Barrel per wood (seven lumber around one salt); fill with 16 salt like a composter, then it holds 9 stacks of Salt-Cured food that keep 1 to 2 years (Salt-Packed). New optional Aes side quest "Salt Barrel" after the tub quest, and a Liber Coloni "Salt Barrels" page. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.10** (2026-12-11, replaces 1.0.9; md5 77dcf7cb): more anvil station layout work; the station bar shows Perfected Anvil Helper's 0-140 numbers. Known: Perfected Anvil Helper is laid out for the 1.20 TFC anvil sheet, so its buttons and icons do not line up on TFC 4.2.16's own anvil screen (the Hands-On station draws its own and is fine). Not loaded in game here.
- **Firma Fins 1.1.0** (2026-12-11, replaces 1.0.1; md5 be765767): walking in flippers slaps on soft ground and clacks on hard ground (original sounds, subtitles "Flippers slap"/"Flippers clack"; server config stepSounds, default true). Not loaded in game here.
- **Firma Fins 1.0.1** (2026-12-11, replaces 1.0.0; md5 edc2b811): TFC river currents no longer push a player wearing flippers (Player mixin; server config ignoreRiverCurrent, default true). Flippers quest and Liber Coloni page mention it. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.9** (2026-12-11, replaces 1.0.8; md5 08b88932): anvil station viewed from the other side; the wooden scale is replaced by TFC's own work bar drawn from TFC's anvil texture, so the pack's 0-140 tick overlay shows on it too. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.8** (2026-12-11, replaces 1.0.7; md5 47fe5185): anvil station redone with a side view; the eight technique buttons use TFC's own button and icon textures, laid out as on TFC's anvil screen (sprites cut from tfc:gui/anvil via an atlas source). No pack text described the old chalk marks. Not loaded in game here.
- **Hands-On TFC Fishing 1.3.0** (2026-12-11, replaces 1.2.2; md5 99810365): sneak and use the tackle basket to set it down as a block (new block handson_tfc_fishing:tackle_basket, keeps its contents when broken); plain use still opens it in hand. Fishing side quest text mentions setting it down. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.7** (2026-12-11, replaces 1.0.6; md5 acea6090): quern visual fixes: leaving the quern no longer flashes (the stone turns smoothly back to rest), and the view comes from the player's side so the camera does not swing round. No content change. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.6** (2026-12-11, replaces 1.0.5; md5 c7e1c5cf): the quern handle can be grabbed again after a partial turn, and item counts at every station are readable (optional client mixin on Diegesis's SceneRenderer, require 0). No content change. Not loaded in game here.
- **Hands-On TFC Fishing 1.2.2** (2026-12-11, replaces 1.2.1; md5 405d03d4): client visual fix only: after taking a hook off a pole with a float, the see-through hook and its click spot sit where the hook hangs (they were too high). Not loaded in game here.
- **Hands-On TFC Fishing 1.2.1** (2026-12-11, replaces 1.2.0; md5 eb2c43ed): client visual fix only: free slots in the pole-rigging screen's inventory strip get a light rim. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.5** (2026-12-11, replaces 1.0.4; md5 507d2286): quern fixes: flour can be taken at the station, grain is no longer drawn twice, and the handle hitbox is only the wooden peg. No content change. Not loaded in game here.
- **Temperature Trend 1.1.0** (2026-12-11, replaces 1.0.0; md5 32047a20): the Shift readout shows body temperature in degrees (37.0 °C normal, damage at 40.0 °C hot / 35.0 °C cold; C or F follows Cold Sweat's setting; readout.units = SCORE restores the old numbers). Liber Coloni "Reading the Gauge" rewritten to match. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.4** (2026-12-11, replaces 1.0.3; md5 7210b50c): turning the quern no longer shows a second, still handstone clipping through the turning one (client-only mixin on TFC's QuernBlockEntityRenderer). Visual only. Not loaded in game here.
- **Hands-On TerraFirmaCraft 1.0.3** (2026-12-11, replaces 1.0.2; md5 3c1e374a): idle stations no longer draw their own parts on the block, so there is no phantom handstone on an empty quern and no loose lid planks or paper by barrels, vessels, powderkegs and anvils. Visual only. Not loaded in game here.
- **Hands-On TFC Fishing 1.2.0** (2026-12-11, replaces 1.1.1; md5 0aa2c5e8): the pole build screen's click spots sit on the float, hook and bait. New Tackle Basket (9 slots for tackle; shaped recipe: 5 tfc:straw + 2 tfc:jute_fiber). No other recipe in the pack uses straw with jute, and the pack's KubeJS doesn't touch straw or jute recipes. The Gone Fishing quest now mentions the basket. Not loaded in game here.
- **Firma Veins for EMI 1.0.4** (2026-12-11, replaces 1.0.3; md5 1a19a432): the biome list in the "Where" tooltip scrolls with the mouse wheel. Client only; no config or data changes. Not loaded in game here.
- **Traveler's Railways 1.6.4** (2026-12-11, replaces 1.6.3; sha1 06ba270a): curve sections take time to break and show cracks; sneak-right-clicking a curve's end with rails starts new track from it; blocks can't be placed where a curve runs. Ids and saves unchanged. The Curves quest and the Liber Coloni page now mention carrying on from a curve's end. Not loaded in game here.
- **Hands-On TFC Fishing 1.1.1** (2026-12-11, replaces 1.1.0; md5 80a6c6a1): bait is now drawn on the hook (client models only). No config, id or data changes. Not loaded in game here.
- **Firma Post 1.0.0, rebuilt** (2026-12-11, md5 42837b66, Firma Post commit 0dedb42; replaces md5 00304835): the owner can sneak and use their mailbox with an empty hand to rename it. The Cursus Publicus quest and the Liber Coloni "The Post" page now mention it. Not loaded in game here.
- **e4mc relay, two clients, full pack** (2026-12-11): two copies of the instance (e4mc, Krypton FNP, compat 1.0.0) on this machine. The host opened a new TFC world to LAN and got an e4mc domain. The friend joined through `*.na.e4mc.link`, not the LAN address. Chat went both ways, each saw the other, and the friend walked about 110 blocks into new chunks after a 1,100-block teleport. No inflate, decompression or disconnect lines in either log. With offline test accounts the LAN world must be in offline mode: the first try got "Invalid session" from Mojang auth, which is expected. LAN Server Properties was added to the host test copy only, to switch Online Mode off. Real accounts need no change. Logs: `D:\atlauncher\claude-trash\e4mc-test\relay-logs`.
- **Firma Salting 1.0.1** (2026-12-11, replaces 1.0.0): the tub refuses items without TFC food data (e.g. vanilla cod), which were sealed in and used salt for nothing. No config, recipe or save changes.
- **Hands-On TerraFirmaCraft 1.0.2** (2026-12-11, md5 2048ee74..., replaces 1.0.1): dedicated servers only; station switches changed in handson_tfc-server.toml while running now reach online players.
- **Firma Veins for EMI 1.0.3** (2026-12-11, md5 cf2c9a65..., replaces 1.0.2): rejoining a server no longer rebuilds EMI twice (about 3 s per rejoin). Drop-in.

## 2026-12-13: mod updates
- Updated (Modrinth): AFC 2.1.4, JEI 19.76.1.484, Moonlight 3.9.6, Sophisticated Backpacks 3.26.27 / Core 1.5.49, Entity Culling 1.12.3, Distant Horizons 3.4.1, Immersive Optimization 0.3.0, OBE 1.2.16-patch.1, Cloth Config 15.0.166, Reliable Gliders 2.2.1, Vivecraft 1.3.19, Customizable Player Models 0.6.28a, CreativeCore 2.13.58; Diegesis 1.0.0-beta.26; Traveler's Railways 1.6.26 (from _FINALS).
- Held back: Sodium 0.8.15 (with Sodium Extra 0.9.7 and Reese's 2.2.9, which require it) crashes chunk rendering: TFC Volcanoes calls `MutableQuadViewImpl.hasColor()`, which 0.8.15 removed. Stay on Sodium 0.8.13 / Extra 0.9.5 / Reese's 2.2.6 until TFC Volcanoes updates.
- FTB Quests 2101.1.41, FTB Library 2101.1.41, FTB Chunks 2101.1.25 and FTB XMod Compat 21.1.15 (from maven.ftb.dev). The new FTB Quests no longer resolves "{lang.key}" titles (every title read "<Error> {tr.q...}"), so tools/questgen.py now writes the quest text straight into the quest files and deletes FTB's stale quests/lang folder; the tr.q.* keys are gone from kubejs lang. Quest ids are unchanged, so saved progress carries over. Tested: chapter and quest titles, a description with colours and its gold guide link.
- Checked current: Sacks 'N Such 1.3.0-beta.2 (GitHub), TFC Debark 1.0.6, FTB Teams/Ultimine/Filter System; every Travelboy22 jar matches _FINALS. CurseForge pages sit behind a Cloudflare check, so FTB was checked on maven.ftb.dev.
- Tested in game: launches, 22 recipe parse warnings (was 23; AFC fixed one), KubeJS 18/18 scripts with 0 errors, quest book titles, Hands-On quern station (Diegesis beta.26), backpack, glider, Traveler's Railways locomotive from before the update still drives.

## 2026-12-13: full quest text review
- Every quest (480) checked: a script for items, tags, guide links, observation targets and formatting; five reviewers read every line against the jars, KubeJS and configs; every chapter opened in game.
- About 95 text fixes across all chapters (wrong recipes, swapped climates, missing steps, contradictions, typos). The agri chapter text is generated, so fixes went into tools/quests/42_agri.py and agri_data.json.
- Quests that could not be completed, now fixed: thatch bed (no item; now an observation), ceramic roof (block only; now the roof tile), Caupona snail (bait needs walnuts, which never grow; quest dropped), carts and plough (now any wood via the cart mod's tags), furniture chair (any wood), Textile scarves (wrong ids), five bucket-of-fluid tasks (TFC buckets keep their own id; now checkmarks, since FTB's fluid task does not draw from a TFC wooden bucket), the wireless terminals.
- Pack scripts: wireless terminal recipe defined again (Tom's Simple Storage in TFC disables it); Create saw cuts TFC and AFC logs into 8 lumber; Caupona recipes take TFC chalk instead of calcite, which a TFC world never has (tessellation workbench, calcite columns); dead flint-and-steel iron swap removed (TFC's recipe is flint and a steel rod).
- Tom's Creative Crafting: its own Logistics Ledger says to use the packager way when Create: Factory Logistics is installed (it is), so the quest and Liber Coloni now say: a packager on an Inventory Interface with the Stock Link on it, packages routed by Frogport or belt.
- Tested in game afterwards: wireless terminal crafts (emerald recipe); tessellation workbench crafts with chalk; the saw strips a raw log (TFC Debark's recipe) and cuts the stripped log into 8 lumber (quest says two passes); kapok logs give frankincense; the thatch bed quest completes on looking at a built bed.
- Create trains drive: with test bridge 0.3.3, the glued station-built train ran both ways on its track (2279 to 2284, back to 2269). The quest and Liber Coloni now say the controls face away from the station (that is what assembly needs; W does not follow the controls' facing).

- **Firma Medica 1.0.1** (2026-12-13, md5 62d4280b, replaces 1.0.0): right-click an acacia log with a knife for myrrh, a kapok log for frankincense (stripped log, 35% where the yearly average is 15 °C or more). New config keys knifeResinTapping, resinChance, resinMinTemperature. The unguentarium quest and the Liber Coloni farm page now mention tapping.
- **Hands-On TerraFirmaCraft 1.0.62** (2026-12-13, md5 6663cde0, replaces 1.0.61): on the anvil a shift-clicked hammer and flux go to their own slots, not the work spot. No config changes.
- **Hands-On TerraFirmaCraft 1.0.63** (2026-12-13, md5 fb4a2188, replaces 1.0.62): mod-list description only (TFC's screen opens from the sheet of paper in the station view; with Carry On, Shift + use with an empty hand picks the block up). Only META-INF/neoforge.mods.toml differs from 1.0.62, so not relaunched.
- Hands-On TerraFirmaCraft 1.0.64: knapping fixes (a taken head leaves the result spot at once; a quick drag knocks off every square it crosses; the knock sound no longer depends on the held stack).
- Hands-On TerraFirmaCraft 1.0.65: the knapping piece sits higher on screen, closer and facing the camera (scene camera only).
- Hands-On TerraFirmaCraft 1.0.66: knapping rework (forward camera on a tilted piece, the result lies flat facing the camera, a taken piece flies to the inventory from where it was clicked).
- Hands-On TerraFirmaCraft 1.0.67: blocks between the camera and the knapping piece fade; the first click after taking a piece now knocks a square.
- Hands-On TerraFirmaCraft 1.0.68: the knapping piece and result draw over the world, so the station's own block no longer hides them.
- Hands-On TerraFirmaCraft 1.0.69: the knapping piece draws over the world every frame.
- Hands-On TerraFirmaCraft 1.0.70: the knapping layout is drawn at 0.45 scale close to the eye, so the looked-at block can't cover the piece.
- Hands-On TerraFirmaCraft 1.0.71: the knapping view closes by itself when the last piece is taken and too little is left in hand.
- MidnightLib 1.10.1 (from 1.10.0).
- Achievements Optimizer 3.0.0 (from 2.1.0).
- TFC Immersive Portals 6.0.7-tfc.2: the first-start screen's icon draws (was a magenta/black square).

## 2026-12-16: Dynamic Trees, Concrete Flow, Ore Washing, millstone flour
- **Dynamic Trees 1.7.2 + Dynamic Trees - TFC 3.0.1** (MIT, Modrinth). Wild TFC trees grow as Dynamic Trees (checked: `dttfc:rosewood_branch` in a new world) and drop seeds instead of saplings. It covers TFC's 20 woods only. AFC's woods stay normal TFC trees; the Overseer was asked for a Dynamic Trees AFC port session (the 1.20.1 original is MIT). Firma Medica's resin tapping only knows TFC log blocks, so its session was asked to accept `dttfc:acacia_branch` / `dttfc:kapok_branch`.
- **RNR Concrete Flow 1.1.0** (Atfaster, MIT, CurseForge): one bucket of concrete fills up to 25 connected Roads and Roofs foundations.
- **TFC Ore Washing 1.1.7** (sirRobson, AFL-3.0, CurseForge): crushing, washing and briquettes for ore. It ships its own Create milling, crushing and splashing recipes. Three of its splashing recipes log a KubeJS "falling back to vanilla" warning and still load (25 recipe warnings, was 22).
- **Farmer's Delight TFC 1.1.0** (from 1.0.8, CurseForge only). Farmers TFC (Vvxzv, All Rights Reserved) does the same job; the two override 111 of the same Farmer's Delight recipes, so only one can be in the pack.
- **Millstone as quern:** `tools/quern2create.py` now also turns the food quern recipes into Create milling (11: six TFC flours, olive paste, Firmalife masa flour, soybean paste, red and white smashed grapes). Rotten input is refused. Create can't copy food data, so milled flour starts fresh where the hand quern keeps the grain's age (tested: grain from 30000 gave flour dated 72000). The Ferrum millstone quest and the Liber Coloni page "Food in the Mill" now say so.
- Not added: Particle Rain (MIT). With this pack its rain draws as translucent blue squares; and with Particle Rain removed the same squares show in rain in the user's instance too, so the cause is something already in the pack. No open-source mod does local weather systems: Weather2, ProtoManly's Weather (+ PMWeather TFC) and Weather Flux are all All Rights Reserved.
- FTB Quests re-saves every quest file into its own `lang/en_us.snbt` (text unchanged, chapter order numbers renumbered) each time the game closes. The repo keeps questgen's output; to stop the churn, questgen should write FTB's lang format itself. While restoring the game-saved files, the instance's `options.txt` was overwritten with the pack default (9 lines of the instance's own settings lost, e.g. the accessibility first-start screen shows again).
- Test pack: `refresh` rerun with CurseForge ids for the three CurseForge-only jars; bundle now `bundle-3ceecdb32538.zip` (16 jars: the new Salting and Medica builds are not on CurseForge yet) still needs uploading to `pack-bundle`.
- Launch-checked in the user's instance: 192 mods, 20413 recipes, KubeJS 18/18 scripts with 0 errors, the new millstone recipes registered.
- **Firma Salting 1.1.1** (2026-12-16, md5 855b91c5, replaces 1.1.0): EMI and JEI show a Salt Curing category (2 food + 1 salt -> 2 Salt-Cured food, sealed 2 days, every salting tub as workstation) and a Salt Barrel info page. Checked in game: raw cod's uses list the category once (the JEI plugin stands down under EMI).
- **Firma Medica 1.0.2** (2026-12-16, md5 54c574da, replaces 1.0.1): knife tapping and bark stripping work on Dynamic Trees branches (acacia, kapok, willow; optional tag entries, no DT dependency). Checked in game on a grown acacia: four trunk taps gave 1 myrrh, each tapped block became a stripped branch of the same radius, and the tree stayed whole.
- **Porta Amicorum rebuild** (2026-12-16, sha1 58a2efb8..., replaces 54b7dbdd...): smoother walk-in. The player's data is read off the render thread, and EMI Loot's tables are reused instead of resent (about 800 messages replayed after the crossing, was about 13,000). Tested by the Porta session in its two-player pack copies. Launch-checked in the user's instance: 192 mods, the gate in claude-playthrough is intact, no Porta errors.
- **Firma Fins 1.1.2** (2026-12-16, md5 e42e6d83, replaces 1.1.1): EMI and JEI show a worked repair example for every pair of flippers (worn pair + 2 of #firmafins:flipper_repair) and an info page on wear and repair; the two tags have names now; the JEI plugin stands down under EMI. Checked by the Fins session in a dev client (EMI alone, JEI alone). Checked in the user's instance with EMI and JEI together: the pages show once, with no JEI duplicate (192 mods, KubeJS 0 errors, no errors from these mods).
- **Traveler's Railways 1.6.27** (2026-12-16, sha1 5cdff307..., replaces 1.6.26): EMI and JEI show the special recipes as worked examples (88 sign-rewood, 32 stock-restyle) plus info pages on the signs and on the locomotive and coach; the JEI plugin stands down under EMI. 74/74 game tests pass. Checked in the user's instance with EMI and JEI together: the pages show once, with no JEI duplicate (192 mods, KubeJS 0 errors, no errors from these mods).
- **Firma: Civilization (Unofficial Port) 1.0.3** (2026-12-16, md5 e0b1b50c, replaces 1.0.2): EMI and JEI categories Boat Frames (11 rowboats + 11 sloops by wood), Sloop Construction (11 stages) and Dugout Canoe (9 woods), looked up from the Rowboat, Sloop and Dugout Canoe items (now named instead of "ICON ONLY"); the JEI copy stands down under EMI. Checked by the port session in a dev client. Checked in the user's instance with EMI and JEI together: the pages show once, with no JEI duplicate (192 mods, KubeJS 0 errors, no errors from these mods).
- **Firma Medica 1.0.3** (2026-12-16, md5 3fd4a3ef, replaces 1.0.2): EMI and JEI category Knife Work (willow bark; myrrh and frankincense at 35% where the yearly average is 15 °C or more, numbers from the server config; any knife as workstation), an info page on Wild Mint and Wild Lavender, and EMI tag names. The JEI copy stands down under EMI. Checked by the Medica session in a dev client (EMI alone, JEI alone). Checked in the user's instance with EMI and JEI together: the pages show once, with no JEI duplicate (192 mods, KubeJS 0 errors, no errors from these mods).
- **Firma Nets 1.9.0** (2026-12-16, replaces 1.8.1): EMI and JEI category Fishing Nets (lake, river and salt-water catches with their conditions and the set net's rate), the cast-net mending shown as a crafting example (half-worn net + 2 jute fiber), info pages on both nets. The catch table is sent to clients on join and after /reload (optional channel). The JEI copy stands down under EMI. Checked by the Nets session in game (EMI alone, JEI alone). Checked in the user's instance with EMI and JEI together: the pages show once, with no JEI duplicate (192 mods, KubeJS 0 errors, no errors from these mods).
- **Firma: Civilization (Unofficial Port) 1.0.4** (2026-12-16, md5 1924ab49, replaces 1.0.3): EMI rowboat pages widened to 184 px, so the hint line "Frames, then planks, then bolts" fits. Checked in the user's instance.
- **Arbor Dynamica 1.0.0** (2026-12-16, Travelboy22, MIT, new): ArborFirmaCraft's 59 trees as Dynamic Trees next to Dynamic Trees TFC, with AFC's climates (without it DT TFC's forests replace TFC's and no AFC tree generates). Only new chunks get them. Built and tested by the Arbor Dynamica session. In the user's instance: loads (one known DT warning for the dead jaggery palm); a baobab grown from an Arbor Dynamica sapling has `arbordynamica:baobab_branch` up to radius 8.
- **Felling fix (pack):** Dynamic Trees' branches are in `#minecraft:logs`, so Falling Trees grabbed every DT tree as well, and a felled tree dropped no wood at all (both mods' falling-tree entities spawned). `kubejs/startup_scripts/terraforma/falling_trees.js` now blacklists every DT branch, root and trunk-shell block (187, read from the block registry when the server starts and the client joins; the config file is ignored by Falling Trees 0.14.0, as noted there). Tested: a grown baobab dropped 7 AFC baobab logs and a full acacia 11 TFC acacia logs plus sticks, after the DT falling tree lands (about 20 s). Small trees give only sticks (DT pays out wood by volume).
- **Arbor Dynamica rebuild** (same 1.0.0 file name, sha1 e8eec336..., replaces 4809a433...): Hardy Chestnut and Mahoe blossom fix. Loads in the user's instance (193 mods, KubeJS 0 errors).
- **Arbor Dynamica rebuild** (same 1.0.0 file name, sha1 dab5e974..., replaces e8eec336...): leaves need shears or Silk Touch. DT TFC's 36 leaves loot tables used 1.20-style tool checks that 1.21 ignores, so bare hands got the leaves block; Arbor Dynamica now overrides them (generated from the DT TFC jar), and its own 115 tables use the right shears tag (`#c:tools/shear`; `c:tools/shears` is empty, so shears never worked on AFC leaves before). Checked in the user's instance: 6 leaves by hand (acacia and baobab) gave no leaves block; shears gave Acacia and Baobab Leaves.
## Next
- Play-test Create: Gradus balance in survival: whether 64 RPM / 2048 SU on Create's own parts is right for the Ferrum horse crank and water wheels.

1. Configs: Create done; TFC at defaults; ModernFix with the two ingredient options off.
2. Quests: main chapters, Popina and side quests done; next, a full play-test of progression.
3. Watch for 1.21.1 ports of Firma: Civilization and TFC Grooming Station.

## 2026-12-13: title screen fixes
- **Logo bigger:** Minecraft draws `minecraft.png` at a fixed 256x44 GUI px, and the old Castellar line already filled the width, so the logo is now Felix Titling at about 1.3x the old height (a mild vertical stretch; a true even scale would need a menu mod such as FancyMenu), with diamond interpuncts. Built by `tools/titlelogo.py` (keeps it above the PROVINCIA ROMANA subtitle).
- **Panorama seams:** the old shots were taken in spectator mode, which counts as flying, so the flying FOV boost widened each face by ~10% and the edges didn't meet. Retaken from the same spot (`claude-scenic`, -1346.5 68.5 3277.5) in a throwaway clone of the instance with FOV 90, FOV effects 0 and `/tp` setting exact rotations. Edge colour mismatch fell from 33–95 to 14–31 (texture noise).
- **Panorama shows the pack's own mods (second pass):** the scene world now also has:
  - a Firma Civ oak sloop on the river and a Firma Nets set-net line;
  - a Firma Post marble Roman mailbox, a Firma Salting tub, Firma Medica wild mint and lavender, and a Hands-On TFC Fishing tackle basket;
  - an armor stand wearing Firma Fins flippers, holding a Hands-On rod and a Creepy-crawlies net;
  - Traveler's Railways track (vanilla rail on a plank causeway) with a parked locomotive, tender and coach (`train_car` with `Part`/`Vehicle`/`TrainYaw` NBT);
  - the Aquaeductus noria moved onto flowing TFC river water (hub 3 above the surface; Status 0 = turning) and feeding a marble TFC aqueduct on three pillars;
  - the Millrace 7x7 wheel at -1352 65 3274, turned by the TFC river alone (the pack's river mode, `river_mode.json`): Flow 3/3, ByFlow, 2.67 RPM, no trough. Its first spot (-1356) sat in still water, which reads Flow 0.
- **Shooting it:** shots are taken with `/tick freeze` so the turning wheels match across the seams. The world is kept at `D:/atlauncher/claude-trash/claude-scenic-allmods-20261213`; the camera is at -1343.5 67.5 3277.5, faces at yaw 90/180/270/0, then up and down.

## 2026-12-14: GenViewer Seasons 1.0.0 added
- New own mod (`GenViewerSeasons-1.0.0-neoforge-1.21.1.jar`, md5 5c4e6ed8..., mod id genviewerseasons), an add-on for TFC GenViewer 2.1.2. It adds:
  - a **Winter Low** map layer (Grid and Chunk Scale; the coldest time of year at sea level);
  - a third click step on the map: coordinates → biome → "Sea level, over the year" (average, low, high, ±3 °C day to day) → clear.
- The pack's `genviewer.js` already turns GenViewer's permissions off, so coordinates show and the full cycle works.
- Tested in claude-playthrough (Grid Scale): click 3 at 3399, 13673 read average 19.9 °C, low (Jul) 16.6, high (Jan) 23.2, which matches TFC's formula. Winter Low renders with no errors in the log.
- The large white glyph at the bottom of GenViewer's info pane is GenViewer's own compass, not a bug.
- **GenViewer Seasons rebuild** (same 1.0.0 file name, md5 bf9154e8..., replaces 5c4e6ed8...): adds a **Summer High** map layer next to Winter Low (Grid and Chunk Scale). The click step is unchanged. Not re-tested in game. This is the release build; the name "GenViewer Seasons" is final.
- **GenViewer Seasons rebuild** (same file name, md5 b068ef6d..., replaces bf9154e8...): the in-game viewer now takes winter and summer from the world's own TFC climate model, so mods that change TFC's seasons are followed. Values in an unmodded world are unchanged. Not re-tested in game.

## 2026-12-14: view distance and FPS counter
- **Distant Horizons:** `lodChunkRenderDistanceRadius` 96 → 192 chunks (about 1.5 → 3 km). `horizontalQuality` stays MEDIUM, so nearby LODs keep their detail and DH's distance drop-off makes the new far band coarser on its own. LOW would have coarsened the near LODs too, and the user wants near detail kept. Expect some FPS cost and more LOD generation while exploring; not measured on the user's PC.
- **FPS counter:** Sodium Extra's FPS overlay is on (`config/sodium-extra-options.json`: show_fps, extended, TOP_RIGHT; the minimap is top-left). It costs almost nothing, unlike F3/BetterF3, which collects and redraws dozens of stats every frame. That file is now synced by `tools/sync_from_instance.py`.
- **Updates:** MidnightLib 1.10.1 and Achievements Optimizer 3.0.0. Sodium 0.8.15, Sodium Extra 0.9.7 and Reese's 2.2.9 stay held back (TFC Volcanoes 2.3.1 is still the latest). The pack launched, loaded claude-playthrough and showed the FPS counter, with no errors from the updated mods.

## 2026-12-14: an Opera chapter for every content mod
The user asked that every content mod Travelboy22 made has its own quest chapter (related mods may share one), and
that utility mods get only a mention. Chapters were drafted from each mod's own repo, jar recipes and docs, then
reviewed and installed here:
- **Hands-On TerraFirmaCraft** (`86_opera_handson.py`, 14 quests): controls, then one quest per hand-worked station, each unlocked by the age quest where its TFC block arrives. The pan quest uses a gravel icon (TFC's pan model draws as nothing in the quest book).
- **Piscatus** (`87_opera_fishing.py`, 18 quests): Hands-On TFC Fishing, Firma Nets, Creepy-crawlies bait, Firma Fins flippers and Firma Salting. Replaces `lapidea.side_fishing`, `aes.side_set_net / side_bait / side_salting_tub / side_salt_barrel` and `iter.flippers`.
- **Firma: Civilization** (`88_opera_firmaciv.py`, 20 quests): replaces the 18 boat quests in Iter. `iter.end` now needs `firmaciv.rowboat`, and their rewards moved to `firmaciv.*`. Fixes from the old text: copper bolts need the bronze anvil, and the oar is two sticks over a wooden slab.
- **Firma Fulcra** (`89_opera_fulcra.py`, 9 quests): replaces `22_aes_fulcra.py`, `32_ferrum_fulcra.py` and `52_ingenium_fulcra.py`. Tiers stay gated on `aes.supports`, `ferrum.wrought_iron` and `ingenium.steel`. The vault quest is an observation of a cured Roman concrete vault. Liber Coloni's supports page now names the chapter.
- **Firma Medica** (`90_opera_medica.py`, 14 quests) and **Firma Post** (`91_opera_post.py`, 6 quests): replace the Medicina row in Flax and `iter.cursus_publicus`.
- **Orders from the Horreum** (`71_horreum_travelboy.py`, now a CHAPTER, 3 quests): Tom's Creative Crafting and Applicable Energies, plus a Logistics Ledger quest. `horreum.end` depends on `orders.*`.
- **Mentions only:** e4mc and e4mc Krypton Compat (welcome, Playing Together); Temperature Trend, the J world viewer with GenViewer Marker and Seasons, and Firma Veins (in the EMI tip), all in Consilia. Terra Natalis was already in Where You Start. Tips moved to order 95.
- Checks: all deps resolve; questgen's item check passes (26 chapters, 528 quests); the audit flags only Liber Coloni links, its known false positives. In game, every new chapter opened and drew all its icons. Quests weren't played through one by one.

## 2026-12-15: TFC Immersive Portals added
- Upstream Immersive Portals 6.0.7 (NeoForge) crashed on world load with the pack's Sodium 0.8.13 (`MixinSodiumOcclusionCuller` wants `OcclusionCuller$Visitor`). At the user's request, the TFC Immersive Portals session forked it (Apache-2.0; mod ids `tfcimmersiveportals` / `_util` / `_extras`; registry namespace still `immersive_portals`, so DH's built-in IP handling still applies). It fixes that crash, a second Sodium break (`Viewport.testSection`) and the AsyncParticles "Async Animation Tick" error.
- Jar `TFCImmersivePortals-6.0.7-tfc.1-neoforge-1.21.1.jar` (md5 a88f60d3...), credited to qouteall and iPortalTeam plus Travelboy22 for the fork. Needs Cloth Config, which the pack has.
- Tested in the pack (claude-playthrough): a freshly lit portal is see-through. Walking through goes straight into Beneath's Nether with no loading screen, and the Overworld shows back through it. FPS stayed around 110–126 in the test client. No errors from the fork in the log.
- Notes:
  - On first start, Immersive Portals shows a 4-page compatibility notice once.
  - Portals lit before this mod stay vanilla until they're broken and relit.
  - Distant Horizons runs with some features limited while Immersive Portals is present (DH's own message).
  - Not tested: Create trains near portals, boats, multiplayer.

## 2026-12-15: test-pack workflow (.mrpack for friends)
- `.github/workflows/test-pack.yml` (Actions > "Test pack (.mrpack)" > Run workflow) builds `TerraFormaRoma-<version>.mrpack` and publishes it as a pre-release `pack-<version>`. ATLauncher imports it (Add Pack > Import, file or URL), and so do Prism and the Modrinth app.
- `tools/mrpack_export.py`:
  - `refresh <instance>` writes `docs/release/mrpack_index.json`: every third-party jar and shader pack as a download link with sha1/sha512 and size. Links come from Modrinth's API by hash, the official FTB maven for the FTB mods, or CurseForge's CDN for files with ids in `cf_ids.json` (Sacks 'N Such, TFC Debark). No third-party jar is uploaded.
  - It also zips the bundled jars into `dist/bundle-<hash>.zip`: our own mods, the `BUNDLE_LICENSED` jars, and Diegesis (MIT). That zip goes onto the `pack-bundle` release.
  - `build` makes the .mrpack from the index, the repo's `pack/` folder and that zip. It stops if the index doesn't match `docs/mods.txt`.
- **After every mod change:** run `refresh`, commit the index, and upload the new bundle zip to `pack-bundle`.
- Tested locally: the 0.0.0-test build (57 MB; 138 downloads, 28 bundled jars) installed into a fresh instance with the same 162 mod files byte for byte, plus the shader and resource packs. It launched with KubeJS 0 errors.
- **Our mods on CurseForge (2026-12-15):** `tools/own_cf_ids.py <instance>` reads the public CurseForge project pages through api.cfwidget.com (project ids come from each mod's publish workflow). It writes `docs/release/own_ids.json` with the file whose name is the pack's exact jar. 20 of 21 are there; Hands-On TerraFirmaCraft 1.0.71 isn't uploaded yet. `cf_export.py` now references those instead of bundling them.
- `mrpack_export.py refresh` downloads each of those CurseForge files and links it only when its contents match the pack's jar. Text files are compared without line endings, since local Windows builds write CRLF and GitHub's builds LF. 19 match; Firma: Civilization's bundled Nifty Ships jar differs, so it stays bundled.
- The bundle is now 9 jars (43 MB): Firma Civ, GenViewer Seasons, Hands-On TFC 1.0.71, TFC Immersive Portals, TFC Ore Tooltips, Steam Powered, Toms Simple Storage in TFC, Via Equina and Diegesis. A fresh install of the 157-download .mrpack gave the same 162 mod files.
- **After a mod change:** run `own_cf_ids.py`, then `mrpack_export.py refresh`, commit, and upload the printed bundle zip to `pack-bundle`.

## 2026-12-15: Porta Amicorum added
- `PortaAmicorum-1.0.0-neoforge-1.21.1.jar` (sha1 e17b8464...), Travelboy22's friend-portal mod (MIT). Requires TFC Immersive Portals.
  - Build a Gatestone frame and light it (flint and steel or the firestarter).
  - Write a friend's e4mc address in an Itinerarium and throw it into the black gate. The gate shows the friend's world live, and walking through is seamless both ways.
- The Porta Amicorum session ran the full two-player test in its own pack clones: view, walk through and back. It fixed the Distant Horizons crashes, ModernFix's suspended server, an AsyncParticles weather NPE, and the book writing to the wrong slot. Known cosmetic issue: the sky in the view can look darker under TFC weather until you step through.
- In the user's instance: the pack loads ("Pack fingerprint … 188 mods"), and a Gatestone gate lights in claude-playthrough with no Porta errors.
- Test pack: `own_cf_ids` and `refresh` rerun. The bundle is 10 jars now (Porta Amicorum added), `bundle-8b739da8869b.zip`; it still needs uploading to `pack-bundle`.
- **Porta Amicorum rebuild** (same 1.0.0 file name, sha1 9f229022..., replaces e17b8464...):
  - The gate view shows the friend's TFC sky and time of day.
  - Walking in takes about 0.3 s instead of 12.6 s; walking home takes 41 ms.
  - Adds optional TFC and Distant Horizons hooks.
  - The Porta Amicorum session tested it in its full-pack copies. Not launched in the user's instance here, because the Porta session held both client slots.
  - The test-pack bundle was refreshed again.
- **Porta Amicorum rebuild** (sha1 255a4e77..., replaces 9f229022...): the real sky shows in views with BadOptimizations; opening a view no longer stalls the game (pack scan and registry loading run in the background); the home world starts off the render thread. In its full-pack copies: no hitch over 300 ms while a view opens, walk-in about 0.25 s, walk home about 45 ms. Not launched in the user's instance (the Porta session held both slots). The test-pack bundle was refreshed.
- **Porta Amicorum rebuild** (sha1 131ce014..., replaces 255a4e77...):
  - Your own world keeps running after you walk out, so the view home is live in about a second.
  - Two-way gates: looking at a friend's world opens yours for them and their gate links back. Only linked friends can join a world opened that way.
  - Up to 3 live views at once.
  - Optional hooks for NeoForge ConfigSync and SpectreLib.
  - Launch-checked in the user's instance: it loads, and the gate in claude-playthrough is intact with no Porta errors. The test-pack bundle was refreshed.
- **Porta Amicorum rebuild** (sha1 3aca7e10..., replaces 131ce014...): walking away from a gate leaves a still picture of the friend's world with nothing left running, and coming back swaps the live view in without black. Look-back links last for the session only. Launch-checked in the user's instance: it loads, the gate is intact, no Porta errors. The test-pack bundle was refreshed.
- **Porta Amicorum rebuild** (sha1 b29c6dac..., replaces 3aca7e10...): fixes a race where your own world could stop right after walking out, leaving the view home unreachable. Distant Horizons now runs inside views without crashing while you're in a friend's world, but far terrain doesn't show in gates yet. Launch-checked in the user's instance: it loads, the gate is intact, no Porta errors. The test-pack bundle was refreshed.
- **Porta Amicorum rebuild** (sha1 16602cf5..., replaces b29c6dac...): players carry their inventory, health, food, effects and the rest of their state through gates, both ways. Launch-checked in the user's instance: it loads, the gate is intact, no Porta errors. The test-pack bundle was refreshed.
- **Porta Amicorum rebuild** (sha1 54b7dbdd..., replaces 16602cf5...): player data of any size crosses a gate, and the traveller exists in one world only. Launch-checked in the user's instance: 192 mods load, the Gatestone gate in claude-playthrough is intact, no Porta errors.

