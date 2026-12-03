// priority: 0
// Terraforma Roma, by Travelboy22.
// Vanilla items that no recipe can make in a TFC world (found with a countRecipes check on 2026-12-02),
// swapped for their TFC equivalents wherever other mods' recipes ask for them.
"use strict";

function registerVanillaReplacements(event) {
  const swaps = {
    'minecraft:chest': '#c:chests/wooden',
    'minecraft:barrel': '#c:barrels/wooden',
    'minecraft:crafting_table': '#c:player_workstations/crafting_tables',
    'minecraft:torch': 'tfc:torch',
    'minecraft:campfire': 'tfc:firepit',
    'minecraft:honeycomb': 'firmalife:beeswax',
    'minecraft:ink_sac': '#c:dyes/black',
    'minecraft:dirt': '#minecraft:dirt',
    'minecraft:bucket': 'tfc:wooden_bucket',
    // Blaze rods (backpack upgrades, a few Create/Railways parts): no blazes, so steel rods.
    'minecraft:blaze_rod': '#c:rods/steel'
  }
  Object.keys(swaps).forEach(from => event.replaceInput({ not: { mod: 'tfc' } }, from, swaps[from]))
}
