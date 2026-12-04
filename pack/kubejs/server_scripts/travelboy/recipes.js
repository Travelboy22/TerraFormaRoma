// TerraFormaRoma, by Travelboy22.
// Recipes for Travelboy22's own mods, fitted to TFC progression:
//   Create: Millrace  - 7x7 wheel at Create's level (Ferrum); 9x9 needs wrought iron sheets; 11x11 needs steel.
//   Vanilla Railways  - vanilla iron ingots become any iron ingot tag (TFC wrought iron counts).
//                       The steam locomotive is a steel-age machine (Ingenium): steel sheets round a Create
//                       fluid tank for its boiler, instead of iron and a vanilla blast furnace. Train Controls
//                       (fuel-free home-built trains) need an electron tube, so they come in Ingenium too.
//                       The schedule takes black dye instead of an ink sac (ink sacs only drop from squid).
//                       kubejs/data/neoforge/data_maps/item/furnace_fuels.json makes TFC coals burn in its locos.
//   Tom's Creative Crafting - its guide book recipe already uses Create/Tom's items; nothing to change.
"use strict";

function registerTravelboyRecipes(event) {
  event.replaceInput({ id: 'createmillrace:water_wheel_9x9' }, '#minecraft:planks', '#c:sheets/wrought_iron')
  event.replaceInput({ id: 'createmillrace:water_wheel_11x11' }, '#minecraft:logs', '#c:sheets/steel')
  event.replaceInput({ mod: 'vanillarailways' }, 'minecraft:iron_ingot', '#c:ingots/iron')
  event.remove({ id: 'vanillarailways:steam_locomotive' })
  event.shaped('vanillarailways:steam_locomotive', ['  B', 'SFS', 'MSM'], {
    B: 'minecraft:iron_bars', S: '#c:sheets/steel', F: 'create:fluid_tank', M: 'minecraft:minecart'
  }).id('terraforma:vanillarailways/steam_locomotive')
  event.replaceInput({ id: 'vanillarailways:train_controls' }, 'minecraft:redstone', 'create:electron_tube')
  event.replaceInput({ id: 'vanillarailways:schedule' }, 'minecraft:ink_sac', '#c:dyes/black')
}
