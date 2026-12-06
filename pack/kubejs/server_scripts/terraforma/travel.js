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
}

function registerTravelItemTags(event) {
  event.removeAll('reliable_gliders:glider_repair_items')
  event.add('reliable_gliders:glider_repair_items', 'tfc:wool_cloth')
}
