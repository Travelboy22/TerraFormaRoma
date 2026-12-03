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
  // Water sources may only be moved once the player has a red or blue steel bucket. The backpack pump
  // upgrade can pick up and place fluid blocks in the world, so it needs a steel bucket, not a wooden one.
  // (Its recipe type, sophisticatedcore:upgrade_next_tier, is not reached by replaceInput, so it is rebuilt.)
  const pumpUpgrade = 'sophisticatedbackpacks:pump_upgrade'
  event.remove({ id: pumpUpgrade })
  event.custom({
    type: 'sophisticatedcore:upgrade_next_tier',
    category: 'misc',
    pattern: ['GUG', 'PBS', 'GUG'],
    key: {
      B: { item: 'sophisticatedbackpacks:upgrade_base' },
      G: { tag: 'c:glass_blocks' },
      P: { item: 'minecraft:piston' },
      S: { item: 'minecraft:sticky_piston' },
      U: [{ item: 'tfc:metal/bucket/red_steel' }, { item: 'tfc:metal/bucket/blue_steel' }]
    },
    result: { id: pumpUpgrade, count: 1 }
  }).id('terraforma:sophisticatedbackpacks/pump_upgrade')

  Object.keys(swaps).forEach(from =>
    event.replaceInput({ not: [{ mod: 'tfc' }, { id: pumpUpgrade }] }, from, swaps[from]))
}
