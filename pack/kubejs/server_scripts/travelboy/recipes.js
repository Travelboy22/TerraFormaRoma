// TerraFormaRoma, by Travelboy22.
// Recipes for Travelboy22's own mods, fitted to TFC progression:
//   Create: Millrace  - 7x7 wheel at Create's level (Ferrum); 9x9 needs wrought iron sheets; 11x11 needs steel.
//   Vanilla Railways  - vanilla iron ingots become any iron ingot tag (TFC wrought iron counts).
//   Tom's Creative Crafting - its guide book recipe already uses Create/Tom's items; nothing to change.
"use strict";

function registerTravelboyRecipes(event) {
  event.replaceInput({ id: 'createmillrace:water_wheel_9x9' }, '#minecraft:planks', '#c:sheets/wrought_iron')
  event.replaceInput({ id: 'createmillrace:water_wheel_11x11' }, '#minecraft:logs', '#c:sheets/steel')
  event.replaceInput({ mod: 'vanillarailways' }, 'minecraft:iron_ingot', '#c:ingots/iron')
}
