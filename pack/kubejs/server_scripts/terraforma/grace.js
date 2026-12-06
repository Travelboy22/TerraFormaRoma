// TerraFormaRoma, by Travelboy22.
// Spawn grace: nobody should be eaten by a bear in their first minutes. For a new player's first day
// (GRACE_FIRST_JOIN ticks, as long as Cold Sweat's first-day temperature immunity) and for a short while after
// every respawn, land predators (TFC's bears, big cats, wolves, hyenas, crocodiles) and night monsters that come
// within GRACE_RADIUS blocks quietly disappear. Animals that only fight back (bison, boar, moose) are untouched,
// as are named animals. The time left is a countdown in the player's own saved data, so it survives restarts
// and only runs while the player is online.
"use strict";

const GRACE_FIRST_JOIN = 24000   // ticks: one Minecraft day
const GRACE_RESPAWN = 2400       // ticks: two minutes after each respawn
const GRACE_RADIUS = 48
const GRACE_EVERY = 40           // ticks between sweeps
const GRACE_LEFT = 'terraforma_grace_left'
const GRACE_GIVEN = 'terraforma_grace_given'
const GRACE_PREDATORS = [
  'tfc:black_bear', 'tfc:grizzly_bear', 'tfc:polar_bear',
  'tfc:cougar', 'tfc:panther', 'tfc:lion', 'tfc:sabertooth', 'tfc:tiger',
  'tfc:wolf', 'tfc:direwolf', 'tfc:hyena', 'tfc:crocodile'
]

function graceStart(player, ticks) {
  if (ticks > player.persistentData.getInt(GRACE_LEFT)) player.persistentData.putInt(GRACE_LEFT, ticks)
}

function graceOnFirstJoin(event) {
  const data = event.player.persistentData
  if (!data.getBoolean(GRACE_GIVEN)) {
    data.putBoolean(GRACE_GIVEN, true)
    graceStart(event.player, GRACE_FIRST_JOIN)
  }
}

function graceOnRespawn(event) {
  graceStart(event.player, GRACE_RESPAWN)
}

function graceTick(event) {
  const server = event.server
  if (server.getTickCount() % GRACE_EVERY !== 0) return
  server.players.forEach(player => {
    let left = player.persistentData.getInt(GRACE_LEFT)
    if (left <= 0) return
    player.persistentData.putInt(GRACE_LEFT, Math.max(0, left - GRACE_EVERY))
    player.level.getEntitiesWithin(player.boundingBox.inflate(GRACE_RADIUS)).forEach(e => {
      if (e.isPlayer() || e.hasCustomName()) return
      if (GRACE_PREDATORS.indexOf(String(e.type)) >= 0 || e.isMonster()) e.discard()
    })
  })
}
