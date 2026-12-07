# TerraFormaRoma: design document (draft for approval)

Minecraft **1.21.1, NeoForge 21.1.x**, ATLauncher. Author: Travelboy22. Builds on the phase 1 analysis
(`phase1-tfg-analysis.md`). Mod availability below was checked on Modrinth for 1.21.1 NeoForge on 2026-12-02.

**What 1.21.1 changes compared with TFG (1.20.1):**
- **TFC 4.x** (4.2.16) instead of 3.2. Firmalife 3, AFC 2, Beneath 2 and KubeJS TFC 2 are its add-on
  generation. TFC 4 reworked a lot, so TFG content can't be copied 1:1.
- **KubeJS 7** (2101.x) instead of KubeJS 6. TFG's scripts serve as **design reference and logic only**; every
  script is written fresh for the new API. This also makes the license question easier.
- **Create 6.0.10**: newer than TFG's 6.0.8, with the same package and factory-gauge logistics.
- **Steam 'n' Rails exists for 1.21.1 only as an unofficial beta port** ("Steam 'n' Rails NeoForge"
  0.3.0-beta.2). Plain Create trains already do stations, schedules and cargo, so S'n'R is optional on top (see
  §3 and the decisions).
- Not on Modrinth for 1.21.1: Firma: Civilization (+Plus), Sacks 'N Such, TFC Ambiental, TFC Lunch Box, TFC
  Grooming Station. They may exist on CurseForge; that gets checked before the build. Replacements are listed
  in §3.
- A plus: your own **Traveler's Railways** mod is being built for 1.21.1 first, so it can join this pack
  directly.

## 1. Vision

TerraFirmaCraft survival with TerraFirmaGreg's discipline (long quest-led progression, every mod tied into TFC
materials, a tuned performance stack), but the endgame is a **Roman province**, not a power grid:

- grow, mill, press, preserve and age food and drink;
- move water with aqueducts and wheels, goods with carts, barges and steam trains;
- and finally, as a narrative leap, found the **Horreum**: a central warehouse (Tom's Simple Storage) that your
  rail network feeds, with a slow workshop (*officina*) that crafts from it on its own.

Target length: about 80–150 hours. TFG is several hundred. No electricity, space, computers or machine tiers.

**Design rules:**
1. Every tier makes **something new to do**, not just a bigger number.
2. TFC's anvil tier remains the single progress marker, as in TFG.
3. Machines are few, visible and slow (Create). Throughput comes from **logistics** (moving goods between
   farms, mills, mines and towns), not from overclocking.
4. Food and drink are a real economy: preserved, aged and varied food gives the strongest buffs (TFC nutrition,
   aged alcohol). This is the "fun systems" focus.

## 2. Tiers (ages)

| # | Age | Anvil / gate | New systems | Capstone quest |
|---|---|---|---|---|
| 0 | **Welcome** | – | field guide, teams, how quests work | – |
| I | **Aetas Lapidea** (Stone Age) | – | knapping, pit kiln, pottery, foraging, first crops, water and food | copper anvil |
| II | **Aes** (Bronze Age) | copper → bronze anvil | bronze tools, quern, barrels (brining, beer), Astikor carts (plow, supply cart), Roads and Roofs | bronze anvil |
| III | **Ferrum** (Iron Age) | bloomery → wrought iron anvil | iron tools, **horse power** (horse crank → millstone, press, chopping board), first water wheel, Via Romana roads, Firmalife kitchen and cellar, husbandry | wrought iron anvil |
| IV | **Ingenium** (Roman Engineering) | blast furnace → steel anvil | Create mechanical power (water wheels, windmills, shafts), **aqueducts and irrigation** (pumps, pipes, Firmalife sprinklers and greenhouses), mills, presses (oil, wine), mechanical crafting, decorative stonework | first aqueduct watering a greenhouse |
| V | **Vapor** (Steam and Rail) | black steel anvil | Steam Powered boilers and engines, Create steam engine, **Create trains** (stations, schedules; Steam 'n' Rails extras if stable), Create 6 packages and train postboxes | a scheduled train delivering cargo between two stations |
| VI | **Horreum** (capstone, narrative) | the "Imperial Charter" (see §5) | Tom's Simple Storage network, wireless terminal, terminals on trains, slow auto-crafting (*officina*) | the officina crafts its first item unattended |

The **Agricultura** chapter runs alongside II–V. It holds the farming, husbandry, preserved food, wine and
alcohol quests and is gated by the same anvils, as TFG's side chapters are. Red and blue steel stay in TFC as
optional late tools, used for the wireless terminal; they are not a gate.

## 3. Mod list (1.21.1 NeoForge, first pass, about 110–130 mods with libraries)

✔ = on Modrinth for 1.21.1 NeoForge (the MCP installs it). **CF** = CurseForge only; you add it through
ATLauncher's Add Mods screen. **?** = not found for 1.21.1; CurseForge still to be checked.

**TFC core and add-ons**
- ✔ TerraFirmaCraft 4.2.16
- ✔ Firmalife 3.0.16: greenhouses, cellars, wine, cheese, ovens, sprinklers
- ✔ ArborFirmaCraft 2.1, ✔ Beneath 2.0, ✔ Roads and Roofs TFC 1.0
- ✔ TFC Aged Alcohol 3.1
- ✔ TFC Astikor Carts + AstikorCarts Redux
- ✔ TFC Hot or Not, TFC Canes, TFC Weld Button, TFC Vessel Tooltip, TFC Support Indicator, TFCGenViewer,
  TFC Tumbleweed, TFC Ruins
- ✔ Water Flasks (4.0 beta), Barrels 2012
- ✔ Farmer's Delight TFC (optional)
- **Body temperature:** ✔ **TFC Cold Sweat** + Cold Sweat, replacing TFC Ambiental (?). It uses TFC climate,
  cloth insulation and Firmalife heat sources.
- **New candidates on 1.21.1:**
  - ✔ FirmaNutrition (nutrition depth)
  - ✔ TerraFirmaThings Continued (TFC utilities: traversal gear, traps, surveying)
  - ✔ FirmaSupplementaries + Supplementaries (TFC-adjusted decoration and sacks; a candidate to stand in for
    Sacks 'N Such)
  - ✔ TFC Regrowing Forests (renewable timber, useful for long rail and building projects)
  - ✔ TFC Volcanoes (optional)
- **Not available (?):**
  - Firma: Civilization: boats, sails and the compass. The fallback is TFC's own wooden boats; the compass in
    recipes is replaced.
  - TFC Lunch Box, TFC Grooming Station.

**Create and logistics**
- ✔ Create 6.0.10
- ✔ Create Horse Power, ✔ Create: Steam Powered 3.2 (coal and charcoal boilers)
- ✔ Create: Connected, Create Deco, Copycats+
- ✔ Create Threaded Trains, ✔ Create Railways Navigator (optional)
- ✔ Create Factory Logistics (fluid jars in the package network; optional)
- ✔ Steam 'n' Rails NeoForge (unofficial 1.21.1 port, beta): locometal, semaphores, conductors, fuel. Include
  only if it passes testing.
- Later, optional: **Traveler's Railways** (your mod; stations and signals on vanilla rails).
- Not included (your decision): Little Logistics.

**Storage (capstone)**
- ✔ Tom's Simple Storage 2.4.2. Still no auto-crafting in any 1.21.1 version (checked its changelogs).
- ✔ Tom's Simple Storage in TFC: TFC recipes plus a crate for "Huge" TFC items. It may be used, or replaced by
  our own recipes.
- ✔ Create Contraption Terminals (Tom's terminals on trains and contraptions)

**Roman flavour**
- ✔ Via Romana: fast travel only along roads you built
- ✔ FramedBlocks (aqueduct arches, decoration)
- Not available: Let's Forge Bronze and Iron (Roman armour). The fallback is TFC armour, optionally retextured.

**Quests, recipes, UI**
- ✔ KubeJS 7 + KubeJS TFC 2.1 + KubeJS Create + LootJS
- **FTB Quests** + Library + Teams + Filter System + XMod Compat (CF; you add them; 1.21.1 builds exist as
  2101.x), ✔ FTB Quests Optimizer
- ✔ Xaero's Minimap and World Map, ✔ EMI + EMI Loot (+ JEI API bridge if Horse Power still needs it), ✔ Jade,
  ✔ Patchouli, ✔ Sophisticated Backpacks, ✔ Carry On, ✔ Comforts

**Performance** (✔ unless marked)
- ModernFix, FerriteCore, Sodium 0.8 (NeoForge), ImmediatelyFast, Entity Culling, Immersive Optimization,
  Krypton Reno, Particle Core, FPS Reducer, Chunky
- Embeddium is outdated on 1.21.1; Sodium replaces it.
- TFG's Create server limits.

## 4. Integration plan (KubeJS)

**Architecture** (TFG's layout, written fresh for KubeJS 7):
- `main_server_script.js` dispatches to `<mod>/recipes.js | tags.js | data.js` functions.
- Constants live in `startup_scripts/tfc/constants.js`.
- Header on every file: `// TerraFormaRoma, by Travelboy22`, plus a credit line "design inspired by TerraFirmaGreg (LGPL-3.0)" where TFG logic is followed closely.

**Metal map** (no GregTech, so TFC's own parts stand in):

| Create needs | TerraFormaRoma uses |
|---|---|
| iron sheet / plate | `tfc:metal/sheet/wrought_iron` |
| copper / brass / zinc sheet | TFC sheets |
| andesite alloy | tin alloy or bronze via TFC (TFG's createdeco map) |
| shafts, cogs | lumber + bronze/wrought iron rods made on the anvil |
| precision mechanism | sequenced assembly with TFC brass parts |
| train casing, locometal | steel / black steel |

**Tier mapping:**
- bronze anvil: hand crank, horse crank, millstone, chutes
- wrought iron anvil: water wheel, basin, press, andesite casing
- steel anvil: brass casing, mechanical crafter, pumps, deployer, Steam Powered bronze engine
- black steel anvil: Create steam engine, train parts (Create tracks and train casings, plus Steam 'n' Rails locometal if included)
- the Charter: Tom's Storage

**TFC processing in Create:**
- Millstone and crushing wheels grind TFC grain into flour, ores into small ore pieces (a small bonus) and
  olives into paste.
- The mechanical press handles TFC olives, grapes (Firmalife stomping) and sheets.
- The Create mixer can do TFC barrel and pot recipes at scale.

**Food and drink:** port TFG's food generator code (drying, smoking, brining, jams, alcohol), cut down to TFC +
Firmalife. Aged alcohol gets data files.

**Fuel:** Steam 'n' Rails trains burn fuel (charcoal, coal, coke, olive oil?) through the railways fuel
datapack, so trains become part of the economy. This needs Steam 'n' Rails; without it, Create trains run without fuel.

**No blazes:** replace the blaze burner recipe with a "fornax" (fire brick + wrought iron grate + charcoal), or
gate it behind the Beneath. Steam boilers use Steam Powered's solid-fuel burners.

## 5. Capstone: the Horreum and auto-crafting

**Narrative leap.** The Vapor age ends with a quest: "The Governor has seen your trains." It asks for the
**Imperial Charter**, a recipe-only item that needs goods from every system:
- aged wine
- cheese
- preserved meat
- a black steel ingot
- a sealed package delivered by train (a Create 6 package with a train-station address)

Turning in the Charter unlocks the Horreum chapter. In KubeJS, Tom's Storage recipes need the Charter (or a
"ledger" item made from it), so the leap is narrative and the tech tree stays shallow.

**Tom's Storage** works as-is: terminals, connectors, crafting terminal, wireless terminal (red/blue steel), and
terminals on trains via Create Contraption Terminals.

**Auto-crafting.** Tom's Simple Storage has **no auto-crafting on 1.21.1** (not in any 2.x version), and no add-on for it exists on
Modrinth. Three options, in order:

1. **Recommended: Create 6 factory logistics on top of the Tom's network.**
   - A Create *packager* against a Tom's *Inventory Connector* exposes the Horreum to Create's stock network.
   - *Factory gauges* keep a stock level ("keep 64 bread") and order the ingredients.
   - Mechanical crafters, mixers or presses do the work, and packages travel back by chain conveyor or train.
   - It is slow, visible, minimal, needs no new mod, and feeds straight from the rail logistics theme.
   - Needs an in-game test in phase 3 to confirm the packager sees the connector's inventory.
2. **Fallback:** a small custom add-on ("Officina"): one block that holds 1–3 patterns and crafts one item
   every N seconds from a Tom's network it's connected to. You already build NeoForge 1.21.1 mods here, so it's a
   modest project.
3. **Fallback:** Create: SmartCrafter ✔, a 9-recipe crafter block fed by pipes from the connector. Less elegant.

## 6. Quest outline

Rules taken from TFG:
- Square shape for required quests, octagons for tier gates, gears for capstones, hearts for optional quests,
  circles for "Mechanic:" explainers.
- Observation tasks for built structures (pit kiln, aqueduct, mill).
- Field-guide links on quests.
- Almost no item rewards.
- Per-chapter lang files.
- Text is our own, friendly and practical, with a light Roman voice (chapter titles in Latin with English
  subtitles).

| Chapter | ~Quests | Spine | Notable optional branches |
|---|---|---|---|
| Welcome | 8 | field guide, teams, how ages work | – |
| I Aetas Lapidea | 65 | rock → knapping → pit kiln → clay → vessel/mold → first copper → copper anvil | foraging, first crops, water, temperature |
| II Aes | 45 | bronze alloy → bronze anvil → quern, barrel, cart | roads, canoe, beer, brining |
| III Ferrum | 55 | bloomery → wrought iron → horse crank → millstone → water wheel | Via Romana, cellar, cheese, husbandry |
| Agricultura (side) | 70 | crops, fertiliser, greenhouse, animals, preserved food, wine, aged spirits | every TFC food, lunch box |
| IV Ingenium | 50 | blast furnace → steel → Create power → aqueduct → irrigation → press/mill line | mechanical crafting, decor |
| V Vapor | 50 | black steel → boilers → steam engine → tracks → first train → stations/schedules → packages | fuel, navigator, Create Contraption Terminals |
| VI Horreum | 20 | Imperial Charter → storage terminal → connectors → wireless → officina | trains with terminals |
| Tips: tools, combat | 60 | gear by age | – |

About 420 quests in total.

## 7. Decisions (answered 2026-12-02)

1. **Quest mod:** FTB Quests. You add FTB Library, Teams, Quests, Filter System and XMod Compat from CurseForge
   by hand.
2. **Little Logistics:** not included. Create trains are the only rail system. Traveler's Railways
   is still an optional later addition.
3. **Metal depth:** black steel gates trains, as drafted.
4. **Auto-crafting:** Create 6 factory gauges on the Tom's network, tested early. The custom "Officina" add-on
   is the fallback.
5. **Public release:** still open. All scripts are written fresh for KubeJS 7, with credit to TFG where its
   design is followed, so either answer works.
6. **Version (changed 2026-12-02):** Minecraft 1.21.1 NeoForge, not 1.20.1.
7. **Still open after the version change:** whether to include Steam 'n' Rails (unofficial beta port) and
   what to do about the missing FirmaCiv and Sacks 'N Such.

## 8. Phase 3 build plan (after approval)

1. Create a managed instance "TerraFormaRoma" with the MCP and install the Modrinth mods in groups (TFC core →
   Create/logistics → storage → UI/performance). Run `atl_check` and `atl_test_run` after each group, bisecting
   crashes.
2. You add the CurseForge-only mods; I verify.
3. Port the configs (performance, Create limits, TFC server).
4. KubeJS: architecture, then the metal map, Create rebuild, rails, horse power, food and drink, the Charter
   and Tom's.
5. Quests chapter by chapter, testing each chapter's recipes in game with the test bridge.
6. Test the factory-gauge-on-Tom's-connector idea early (step 1–2), since the capstone depends on it.
