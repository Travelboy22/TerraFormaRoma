# TerraFormaRoma, phase 1: analysis of TerraFirmaGreg-Modern

Source: `D:\atlauncher\instances\TerraFirmaGregModern`, TFG-Modern 0.13.19, MC 1.20.1, Forge 47.4.13, 278 mods
(267 jars + resource/shader packs). Read-only analysis, 2026-12-02. Nothing in the instance was changed.

## 0. Structural findings that shape the new pack

- **TFG ships its own TerraFirmaCraft.** `mods\TerraFirmaGreg-Core-Modern-0.9.36.jar` declares the mod ids
  `tfc` ("TerraFirmaCraft fork for TerraFirmaGreg", 3.2.28), `tfcambiental` (TFG Ambiental), `tfc_textile`
  (TFG Textile) and `tfg`, and `tfg` hard-requires `gtceu`. There is no separate TFC jar. TerraFormaRoma must use
  upstream TFC 3.2.x plus upstream TFC Ambiental instead. Add-on versions from TFG need re-checking against
  upstream TFC.
- **GregTech supplies most metal parts.** Tags such as `#forge:plates/*`, `#forge:rods/*`, `#forge:small_gears/*`
  and metal fluids resolve to `gtceu:` items. Greate (tiered Create shafts and cogs) is a GT add-on. So even TFG
  scripts that never mention `gtceu:` depend on GT through tags. **Conclusion: build from TFC + chosen mods and
  port patterns, don't strip TFG.**
- **License:** the TFG repos (Modpack-Modern and Core-Modern) are **LGPL-3.0**. Reusing or adapting their scripts
  is allowed if we keep the license and credit, and keep modified copies under LGPL-3.0. One script
  (`startup_scripts\tfg\blocks.crops.js`) also credits TFC (EUPL 1.2), Beneath (MIT) and TFC Textile (MIT).
  TFG's own textures, lang text and quest text count as part of the repo too. Writing our own quest text is
  cleaner.

## 1. Quest line (FTB Quests)

Settings (`data.snbt`): linear progression mode, square default shape, autoclaim off. All text lives in lang keys
in `kubejs\assets\tfg\lang\en_us\quests\<chapter>.json`, one file per chapter.

| Group | Chapter | Quests | Content |
|---|---|---|---|
| (none) | Welcome to TerraFirmaGreg | 8 | info checkmarks; gives the field guide; gates both stone-age roots |
| Primitive | Stone Age | 79 | knapping, pit kiln, pottery, first copper, copper anvil |
| Primitive | Metallurgy | 113 | anvils T1–T6, bloomery, blast furnace, early Create (Greate), boats, roads |
| Primitive | Steam Age | 51 | GT steam machines, electron/vacuum tube, first circuit |
| Voltaic | LV / MV / HV | 92 / 84 / 76 | GregTech |
| Space | EV / IV | 101 / 3 | GregTech + Ad Astra |
| Tips | Tools / Combat / Progression | 106 / 56 / 18 | lifestyle mods, gear by tier |
| Tech help | Ore processing, GT energy, AE2, CC, elements | 43–78 | reference chapters |

**Spine (hard gates):** rocks → stone tools → pit kiln + clay → saw blade mold → first copper → copper double
ingot → **copper anvil** (gate to Metallurgy) → bronze anvil → bloomery → wrought iron anvil → fire clay
(kaolin + graphite) → blast furnace → steel anvil → **black steel anvil** (gate to Steam Age) → red/blue steel →
bucket ("The Metallurgy Age is officially over") → steam machines → first circuit (gate to LV).

**The anvil tier is the one universal progress marker.** Side chapters (combat, ore processing) gate their
sections on the same anvils, so they stay in step with the main line.

**Mechanics:**
- ~1,650 item tasks. Many use FTB Filter System smart filters, so any matching item or tag counts.
- ~150 checkmarks, 12 observation tasks (look at a built pit kiln or forge), and one gamestage task set by KubeJS
  (drinking water by hand).
- Almost no rewards: 16 functional items in the whole book. Progress is the reward.
- Shape language: square = required, octagon = tier gate, gear = chapter entry or capstone, heart = optional,
  circle = "Mechanic:" explainer.
- 233 optional quests; 144 use "any one dependency" (e.g. any cloth unlocks beds).
- ~60 quest links per chapter mirror quests from other chapters, so cross-chapter gates show up locally.
- 199 quests open the TFC field guide page directly (`guide_page`).

**Worth copying:**
- "Mechanic:" explainer quests placed right where the player first meets a system.
- "What can I make now?" hubs after each tier, fanning out into optional heart quests.
- A tone that's friendly and practical, pointing to the field guide instead of repeating it.
- Observation tasks for in-world structures.
- An explicit "this age is over, go here next" capstone.
- Lang files per chapter.

**Reuse:**
- Stone Age: about 95% TFC. Reusable after swapping `gtceu:` tool heads for TFC ones and dropping the dust quests.
- Metallurgy: the anvil ladder, bloomery, blast furnace and fire clay are pure TFC. Roads (RnR), boats
  (FirmaCiv), Astikor carts and beekeeping all fit Rome.
- Steam Age: almost all GregTech. It has to be rebuilt around Create steam engines and trains.

## 2. Mod integration (KubeJS, 353 server / 130 startup scripts, ~70k lines)

**Architecture:**
- `main_server_script.js` is the only place that registers events. It calls ~229 per-mod functions
  (`register<Mod>Recipes`, `register<Mod>ItemTags`, `registerTFCDataFor<Mod>`).
- Per-mod folders hold only function definitions, split into `recipes.js`, `tags.js`, `data.js`, `loot.js`.
- Constants in `startup_scripts\tfc\constants.js` (TFC woods, stones, metals) are GT-free and reusable.
- A clean, scalable pattern. We copy the architecture.

**Typical integration idiom:**
1. Remove the mod's recipes, keeping a whitelist.
2. Rebuild them from TFC materials (wrought iron, bronze, lumber, cloth) with a hammer or saw as a damaged tool
   in the grid.
3. Make bars and parts on the TFC anvil with `.tier()`.
4. Make Create casings via item application, and the precision mechanism via sequenced assembly.

TFG also adds a GT assembler duplicate and recycling info to each recipe; we drop both.

**Per mod (GT dependency):**

| Folder | Rating | Notes |
|---|---|---|
| create_horse_power | reusable as is | horse crank = fence + small gear + raw rock |
| tfcambiental | reusable as is | clothing from TFC cloth, house tester |
| asticor_carts | small edits | wheels from 8 lumber around a metal ring, per TFC wood |
| framed_blocks, create_connected | small edits | |
| firmaciv | edits | swap `gtceu:brass` fluid for TFC brass; compass from glass, bowl, magnetic rock |
| railways (Steam 'n' Rails) | heavy edits, good logic | tracks from metal rods, mortar and slabs; locometal colours via TFC dyes; conductor caps dyed in a barrel |
| createdeco | edits | replacement map (andesite alloy → tin alloy, iron → wrought iron, industrial iron → steel) |
| tfchotornot, firmalife, backpacks (base) | edits | |
| create, steam_powered, vintage_improvements, greate, tfc | GT-dependent | pattern reference only |

**TFC recipe types used** (KubeJS TFC): heating, sealed/instant barrel, knapping, anvil with tier, welding,
casting, alloy, quern, pot, loom, sewing, scraping, chisel, glassworking, landslide/collapse, bloomery,
blast furnace. Also Firmalife's mixing bowl, vat, oven, drying, stomping and smoking, and AFC tree tapping.
TFC data (heat, size, food nutrition, fuels, fertilizers) is set through `TFCEvents.data`.

**Reusable content:**
- TFG's food system in `server_scripts\tfg\food\`: about 25 generators for cooking, drying, smoking, brining,
  jam and alcohol recipes. The generators have flags to turn off the GT processor path. The data, crop, alcohol,
  soup and preservation files have zero `gtceu:` references, but the generator file needs small edits.
- **The Roman food and farming core can be ported from here.**
- Aged alcohol drinkables: 9 data files.
- A worldgen aqueduct structure in `kubejs\data\tfg\structures`.

**Non-GT TFG content worth recreating** (startup scripts):
- Extra crops: flax, cotton, sunflower, rapeseed, lentil, beans and others, each with a wild variant.
- The flax → linen thread textile chain.
- Spindles, harvest basket, fishing nets.
- Mud bricks, vases, jars per fruit, compost.

Panning and sluicing loot tables are full of `gtceu:` items, so we need our own.

## 3. Performance

**Mods:** ModernFix, FerriteCore, Embeddium + Sodium Extras/Options API, Oculus (shaders), ImmediatelyFast,
EntityCulling, Immersive Optimization (entity/BE tick culling), Radium (Lithium port), Saturn, Krypton Reno
(network), AllTheLeaks, Adaptive Performance Tweaks (item/XP-orb clustering, max 1000 items), FPS Reducer
(idle 10 fps), Smooth Boot, Particle Core, Let Me Despawn, Create Threaded Trains, FastWorkbench/FastSuite,
Packet Fixer, Timeout Fixes, Chunky (pre-generation).

**Configs:**
- ModernFix: dynamic resources and dynamic entity renderers on; `faster_ingredients` and `smart_ingredient_sync`
  off (probably for compatibility).
- Embeddium: deferred chunk updates, fog occlusion, compact vertex format.
- EntityCulling: whitelists for Create pulleys.
- Create server config: `maxBeltLength=5`, `maxRotationSpeed=256`, `maxTrackPlacementLength=128`.
- Server configs ship via `defaultconfigs\` (~60 files).
- No custom JVM args or memory in instance.json.

**Take over:** almost the whole performance stack (all Modrinth-friendly except a few). Leave out the
GT/AE2/space-specific mods.

## 4. Mods to carry over vs drop (first pass, refined in the design)

- **Keep:** TFC core add-ons (Firmalife, AFC, Beneath, RnR, Sacks'n'Such, TFC Aged Alcohol, TFC Astikor Carts,
  Hot or Not, Channel Casting, Lunch Box, Canes, Grooming Station, Scraping, Weld Button, Vessel Tooltip, Support
  Indicator, GenViewer, Macaw's TFC), FirmaCiv (+plus), Create 6.0.8, Steam 'n' Rails, Create Horsepower, Steam
  Powered, Create Connected, Create Deco, Copycats, Framed Blocks, FTB Quests/Teams/Chunks/Filter System, KubeJS
  (+TFC, +Create, LootJS), EMI, Jade, Patchouli, the performance stack.
- **Drop:** gtceu and all its add-ons (Greate, gtcables, gtmutils, terminals, moldraw, matter manipulator), AE2
  and its add-ons, Ad Astra, CC:Tweaked + Advanced Peripherals + MoreRed CCT, TACZ, Immersive Aircraft, MTS,
  Vintage Improvements (GT-dependent integration), TFG Core.
- **Add:** upstream TFC, TFC Ambiental (upstream), Tom's Simple Storage, logistics candidates (Little Logistics
  etc.), possibly Traveler's Railways (user's mod) later.
