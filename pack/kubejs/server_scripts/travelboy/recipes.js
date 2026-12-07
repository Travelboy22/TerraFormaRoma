// TerraFormaRoma, by Travelboy22.
// Recipes for Travelboy22's own mods, fitted to TFC progression:
//   Create: Millrace  - 7x7 wheel at Create's level (Ferrum); 9x9 needs wrought iron sheets; 11x11 needs steel.
//   Traveler's Railways  - since 1.3.0 the mod takes any `c:ingots/iron` itself (TFC wrought iron counts), signs included.
//                       The steam locomotive is a steel-age machine (Ingenium): steel sheets round a Create
//                       fluid tank for its boiler, instead of iron, copper blocks and a vanilla blast furnace.
//                       Train Controls (fuel-free home-built trains) need an electron tube, so they come in
//                       Ingenium too. The schedule takes black dye instead of an ink sac (ink sacs only drop from squid).
//                       The vanilla copper block (for boiler liveries) takes any copper ingot.
//   Tom's Creative Crafting - its guide book recipe already uses Create/Tom's items; nothing to change.
"use strict";

function registerTravelboyRecipes(event) {
  event.replaceInput({ id: 'createmillrace:water_wheel_9x9' }, '#minecraft:planks', '#c:sheets/wrought_iron')
  event.replaceInput({ id: 'createmillrace:water_wheel_11x11' }, '#minecraft:logs', '#c:sheets/steel')
  event.remove({ id: 'travelersrailways:steam_locomotive' })
  event.shaped('travelersrailways:steam_locomotive', ['  B', 'SFS', 'MSM'], {
    B: 'minecraft:iron_bars', S: '#c:sheets/steel', F: 'create:fluid_tank', M: 'minecraft:minecart'
  }).id('travelersrailways:steam_locomotive') // the mod's own id, so the Railway Handbook shows this recipe
  event.replaceInput({ id: 'travelersrailways:train_controls' }, 'minecraft:redstone', 'create:electron_tube')
  event.replaceInput({ id: 'travelersrailways:schedule' }, 'minecraft:ink_sac', '#c:dyes/black')
  // Locomotive liveries restyle the boiler with a vanilla copper block (plain, or left to weather). Vanilla
  // copper ingots never appear in a TFC world, so the copper block takes any copper ingot (TFC copper included).
  event.replaceInput({ id: 'minecraft:copper_block' }, 'minecraft:copper_ingot', '#c:ingots/copper')
}
