// TerraFormaRoma, by Travelboy22.
// Column prospecting: right-clicking stone with a TFC prospector's pick surveys a square column from the clicked
// block straight down to bedrock and lists every ore in it, with its depth and grade. Better metal, wider column.
// Sneak + right-click keeps TerraFirmaCraft's own nearby scan.
"use strict";

// Half-width of the column per pick metal: 0 = 1x1, 1 = 3x3, 2 = 5x5 ...
const PROSPECT_RADIUS = {
  copper: 0,
  bronze: 1, bismuth_bronze: 1, black_bronze: 1,
  wrought_iron: 2,
  steel: 3,
  black_steel: 4,
  red_steel: 5, blue_steel: 5
}
const PROSPECT_COOLDOWN = 20 // ticks
const PROSPECT_MAX_LINES = 10
// Which metal each TFC mineral gives, shown after its name.
const PROSPECT_METAL = {
  native_copper: 'copper', malachite: 'copper', tetrahedrite: 'copper',
  native_gold: 'gold', native_silver: 'silver',
  cassiterite: 'tin', bismuthinite: 'bismuth', garnierite: 'nickel', sphalerite: 'zinc',
  hematite: 'iron', limonite: 'iron', magnetite: 'iron'
}

const $ProspectBlockPos = Java.loadClass('net.minecraft.core.BlockPos')
const $ProspectTagKey = Java.loadClass('net.minecraft.tags.TagKey')
const $ProspectRegistries = Java.loadClass('net.minecraft.core.registries.Registries')
const $ProspectResourceLocation = Java.loadClass('net.minecraft.resources.ResourceLocation')
const PROSPECT_ORES = $ProspectTagKey.create($ProspectRegistries.BLOCK, $ProspectResourceLocation.parse('c:ores'))

function prospectTitle(id) {
  return id.split('_').map(w => w.charAt(0).toUpperCase() + w.substring(1)).join(' ')
}

// Mineral key, display name and grade of an ore block, from its id (tfc:ore/rich_native_copper/granite).
function prospectMineral(block, cache) {
  let hit = cache.get(block)
  if (hit !== undefined) return hit
  const id = String(block.id)
  const m = id.match(/^tfc:ore\/(?:(rich|normal|poor)_)?([a-z_]+)\//)
  if (m) {
    const metal = PROSPECT_METAL[m[2]]
    hit = { key: m[2], name: prospectTitle(m[2]) + (metal ? ` (${metal})` : ''), grade: m[1] || '' }
  } else {
    hit = { key: id, name: String(block.getName().getString()), grade: '' }
  }
  cache.set(block, hit)
  return hit
}

function prospectColumn(event) {
  // event.cancel() ends the handler at once (KubeJS 7), so the survey runs first and TFC's own use is cancelled last.
  if (prospectSurvey(event)) event.cancel()
}

// Returns true when the click was a column survey (or a survey on cooldown), so TFC's own scan must not run.
function prospectSurvey(event) {
  const item = event.item
  const m = String(item.id).match(/^tfc:metal\/propick\/([a-z_]+)$/)
  if (!m) return false
  const radius = PROSPECT_RADIUS[m[1]]
  if (radius === undefined) return false
  const player = event.player
  if (player.isShiftKeyDown()) return false // TFC's own scan
  if (player.getCooldowns().isOnCooldown(item.getItem())) return true

  const level = event.level
  const top = event.block.y
  const cx = event.block.x
  const cz = event.block.z
  const bottom = level.getMinBuildHeight()
  const pos = new $ProspectBlockPos.MutableBlockPos()
  const cache = new Map()
  const oreCache = new Map()
  const found = {}
  for (let x = cx - radius; x <= cx + radius; x++) {
    for (let z = cz - radius; z <= cz + radius; z++) {
      for (let y = top; y >= bottom; y--) {
        let state = level.getBlockState(pos.set(x, y, z))
        let blk = state.getBlock()
        let ore = oreCache.get(blk)
        if (ore === undefined) {
          ore = state['is(net.minecraft.tags.TagKey)'](PROSPECT_ORES) // explicit: is() is overloaded
          oreCache.set(blk, ore)
        }
        if (!ore) continue
        let min = prospectMineral(blk, cache)
        let f = found[min.key]
        if (!f) f = found[min.key] = { name: min.name, count: 0, high: y, low: y, rich: 0, normal: 0, poor: 0 }
        f.count++
        if (y > f.high) f.high = y
        if (y < f.low) f.low = y
        if (min.grade) f[min.grade]++
      }
    }
  }

  player.getCooldowns().addCooldown(item.getItem(), PROSPECT_COOLDOWN)
  try {
    item.hurtAndBreak(1, level, player, broken => {})
  } catch (e) {
    item.setDamageValue(item.getDamageValue() + 1)
  }
  event.server.runCommandSilent(`playsound minecraft:block.stone.hit player ${player.username} ${cx} ${top} ${cz} 1 0.8`)

  const width = radius * 2 + 1
  const list = Object.keys(found).map(k => found[k]).sort((a, b) => b.high - a.high)
  if (list.length === 0) {
    player.tell(Text.gray(`Survey, ${width}x${width} from y ${top} to bedrock: no ore at all.`))
    return true
  }
  player.tell(Text.gold(`Survey, ${width}x${width} from y ${top} to bedrock:`))
  list.slice(0, PROSPECT_MAX_LINES).forEach(f => {
    let depth = f.high === f.low ? `y ${f.high}` : `y ${f.high} to ${f.low}`
    let grades = ['rich', 'normal', 'poor'].filter(g => f[g] > 0).map(g => `${f[g]} ${g}`).join(', ')
    player.tell(Text.of(`  ${f.name}: `).white()
      .append(Text.of(`${f.count} ${f.count === 1 ? "block" : "blocks"}, ${depth}`).gray())
      .append(grades ? Text.of(` (${grades})`).darkGray() : Text.of('')))
  })
  if (list.length > PROSPECT_MAX_LINES) {
    player.tell(Text.darkGray(`  and ${list.length - PROSPECT_MAX_LINES} more.`))
  }
  return true
}
