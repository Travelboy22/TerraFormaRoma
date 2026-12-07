// TerraFormaRoma, by Travelboy22.
// DEBUG probe (2026-12-06): why chopping a tree takes ~30 s. Logs, in kubejs/startup.log, the break speed of
// logs after every mod's BreakSpeed handler (original vs. new speed), the tool, and the player conditions vanilla
// divides by (not on the ground: /5, underwater: /5) plus active trpEffects. Throttled to one line per 20 events.
// Everything is inside try/catch: a probe must never crash the game (the first version did, 2026-12-06 20:30).
"use strict";

let TR_breakProbeCount = 0
NativeEvents.onEvent('net.neoforged.neoforge.event.entity.player.PlayerEvent$BreakSpeed', event => {
  try {
    let trpState = event.getState()
    let trpId = String(trpState.getBlock().getDescriptionId())
    if (!trpId.includes('log') && !trpId.includes('wood')) return
    TR_breakProbeCount++
    if (TR_breakProbeCount % 20 !== 1) return
    let trpPlayer = event.getEntity()
    let trpEffects = ''
    try {
      trpPlayer.getActiveEffects().forEach(e => { trpEffects += String(e.getDescriptionId()) + ' ' + e.getAmplifier() + '; ' })
    } catch (err) { trpEffects = 'n/a' }
    let trpHardness = 'n/a'
    try { trpHardness = trpState.getBlock().defaultDestroyTime() } catch (err) { }
    console.info('[TR-BREAK] block=' + trpId + ' hardness=' + trpHardness + ' tool=' + trpPlayer.getMainHandItem().getDescriptionId()
      + ' original=' + event.getOriginalSpeed() + ' new=' + event.getNewSpeed()
      + ' onGround=' + trpPlayer.onGround() + ' underwater=' + trpPlayer.isUnderWater()
      + ' effects=[' + trpEffects + ']')
  } catch (err) {
    console.info('[TR-BREAK] probe error: ' + err)
  }
})

// Timeline of each mining attempt: when the player starts, aborts, stops and when the block finally breaks, with
// the game time in ticks, so the real break time (and any resets) can be read off.
NativeEvents.onEvent('net.neoforged.neoforge.event.entity.player.PlayerInteractEvent$LeftClickBlock', event => {
  try {
    let trpLcPlayer = event.getEntity()
    let trpLcLevel = trpLcPlayer.level
    let trpLcBlock = String(trpLcLevel.getBlockState(event.getPos()).getBlock().getDescriptionId())
    if (!trpLcBlock.includes('log') && !trpLcBlock.includes('wood')) return
    console.info('[TR-MINE] ' + event.getAction() + ' at ' + event.getPos() + ' ' + trpLcBlock + ' tick=' + trpLcLevel.getLevelData().getGameTime()
      + ' client=' + trpLcLevel.isClientSide())
  } catch (err) {
    console.info('[TR-MINE] probe error: ' + err)
  }
})
// Once a second per side: the exact break progress per tick (all mods included) of the log the player looks at,
// and the game tick, so the real tick rate (ticks per wall-clock second) can be read off.
let TR_progressLastLog = { client: 0, server: 0 }
NativeEvents.onEvent('net.neoforged.neoforge.event.tick.PlayerTickEvent$Post', event => {
  try {
    let trpTkPlayer = event.getEntity()
    let trpTkLevel = trpTkPlayer.level
    let trpTkSide = trpTkLevel.isClientSide() ? 'client' : 'server'
    let trpTkNow = Date.now()
    if (trpTkNow - TR_progressLastLog[trpTkSide] < 1000) return
    let trpTkHit = trpTkPlayer.pick(5.0, 0.0, false)
    if (String(trpTkHit.getType()) !== 'BLOCK') return
    let trpTkPos = trpTkHit.getBlockPos()
    let trpTkState = trpTkLevel.getBlockState(trpTkPos)
    let trpTkBlock = String(trpTkState.getBlock().getDescriptionId())
    if (!trpTkBlock.includes('log') && !trpTkBlock.includes('wood')) return
    TR_progressLastLog[trpTkSide] = trpTkNow
    let trpTkProgress = trpTkState.getDestroyProgress(trpTkPlayer, trpTkLevel, trpTkPos)
    let trpTkFt = 'n/a'
    try {
      let trpFtCfg = Java.loadClass('dev.pandasystems.fallingtrees.config.FallingTreesConfigKt').getFallingTreesCommonConfig().get()
      let trpFtDyn = trpFtCfg.getDynamicMiningSpeed()
      trpTkFt = 'disable=' + trpFtDyn.getDisable() + ' mult=' + trpFtDyn.getSpeedMultiplication() + ' max=' + trpFtDyn.getMaxSpeedMultiplication()
    } catch (err) { trpTkFt = 'error ' + err }
    console.info('[TR-PROGRESS] ft{' + trpTkFt + '} ' + trpTkSide + ' ' + trpTkBlock + ' progressPerTick=' + trpTkProgress
      + ' ticksToBreak=' + Math.ceil(1 / trpTkProgress) + ' gameTick=' + trpTkLevel.getLevelData().getGameTime()
      + ' wallMs=' + trpTkNow)
  } catch (err) {
    console.info('[TR-PROGRESS] probe error: ' + err)
  }
})

NativeEvents.onEvent('net.neoforged.neoforge.event.level.BlockEvent$BreakEvent', event => {
  try {
    let trpBrBlock = String(event.getState().getBlock().getDescriptionId())
    if (!trpBrBlock.includes('log') && !trpBrBlock.includes('wood')) return
    console.info('[TR-MINE] BROKEN at ' + event.getPos() + ' ' + trpBrBlock + ' tick=' + event.getLevel().getLevelData().getGameTime()
      + ' canceled=' + event.isCanceled())
  } catch (err) {
    console.info('[TR-MINE] probe error: ' + err)
  }
})
