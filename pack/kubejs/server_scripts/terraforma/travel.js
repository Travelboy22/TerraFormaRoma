// TerraFormaRoma, by Travelboy22.
// Travel: the Reliable Gliders glider as an early "Archimedes" glider of wood and wool. Its own recipe and
// repair item use phantom membrane, which a TFC world doesn't offer; here it is wool cloth on a lumber frame
// (after the loom and sheep), repaired with wool cloth.
"use strict";

function registerTravelRecipes(event) {
  event.remove({ id: 'reliable_gliders:glider' })
  event.shaped('reliable_gliders:glider', ['CCC', 'LYL', 'S S'], {
    C: 'tfc:wool_cloth', L: '#tfc:lumber', Y: 'tfc:wool_yarn', S: 'minecraft:stick'
  }).id('reliable_gliders:glider')
  // The Nether (Beneath) is reached by an obsidian portal. Flint and steel asks for a vanilla iron ingot, which a
  // TFC world never yields; any iron ingot (TFC wrought iron included) will do.
  event.replaceInput({ id: 'minecraft:flint_and_steel' }, 'minecraft:iron_ingot', '#c:ingots/iron')
  // aleki's Nifty Ships (inside the Firma: Civilization port) keeps its vanilla recipes for ship parts, all from
  // vanilla iron that a TFC world never yields. The port smiths the same parts on the TFC anvil (cleat, anchor,
  // oarlock, cannonball) and has its own cannon, so drop the vanilla ones to keep EMI to the real routes.
  ;['cleat', 'anchor', 'oarlock', 'cannon', 'cannonball'].forEach(p => event.remove({ id: 'alekiships:crafting/' + p }))
}

function registerTravelItemTags(event) {
  event.removeAll('reliable_gliders:glider_repair_items')
  event.add('reliable_gliders:glider_repair_items', 'tfc:wool_cloth')
}
