// priority: 100
// Terraforma Roma, by Travelboy22.
// Startup entry point: registers the pack's own items and blocks.
"use strict";

StartupEvents.registry('item', event => {
  // Capstone: turned in at the end of the Vapor age; needed to build the Horreum (Tom's Simple Storage).
  event.create('terraforma:imperial_charter')
    .maxStackSize(1)
    .rarity('epic')
    .glow(true)
})
