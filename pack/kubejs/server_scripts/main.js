// priority: 100
// TerraFormaRoma, by Travelboy22.
// The only file that registers server events. Each mod folder defines register<Mod>... functions,
// which are called from here (layout inspired by TerraFirmaGreg-Modern, LGPL-3.0).
"use strict";

ServerEvents.tags('item', event => {
  registerCreateItemTags(event)
  registerCreateSteamItemTags(event)
  registerCauponaItemTags(event)
  registerTravelItemTags(event)
})

ServerEvents.tags('block', event => {
  registerCreateSteamBlockTags(event)
})

ServerEvents.recipes(event => {
  registerCreateRecipes(event)
  registerCreateSteamRecipes(event)
  registerCreateProcessingRecipes(event)
  registerTomsStorageRecipes(event)
  registerCauponaRecipes(event)
  registerTravelboyRecipes(event)
  registerVanillaReplacements(event)
  registerFieldGuideRecipes(event)
  registerTravelRecipes(event)
})

ServerEvents.loaded(event => {
  openGenViewerToAll(event)
})

PlayerEvents.loggedIn(event => {
  giveFieldGuideOnFirstJoin(event)
  graceOnFirstJoin(event)
})

BlockEvents.rightClicked(event => {
  prospectColumn(event)
})

PlayerEvents.respawned(event => {
  graceOnRespawn(event)
})

ServerEvents.tick(event => {
  graceTick(event)
})
