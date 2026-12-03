// priority: 100
// Terraforma Roma, by Travelboy22.
// The only file that registers server events. Each mod folder defines register<Mod>... functions,
// which are called from here (layout inspired by TerraFirmaGreg-Modern, LGPL-3.0).
"use strict";

ServerEvents.tags('item', event => {
  registerCreateItemTags(event)
  registerCreateSteamItemTags(event)
})

ServerEvents.tags('block', event => {
  registerCreateSteamBlockTags(event)
})

ServerEvents.recipes(event => {
  registerCreateRecipes(event)
  registerCreateSteamRecipes(event)
  registerCreateProcessingRecipes(event)
  registerTomsStorageRecipes(event)
  registerVanillaReplacements(event)
})
