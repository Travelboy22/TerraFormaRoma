// TerraFormaRoma, by Travelboy22.
// DEBUG probes (2026-12-10), kept in the pack like the other probes:
//   /trfindtree [radius]  the nearest tree bases (a log with no log under it) around the player, for Falling Trees tests
//   /trrow <y> <z> <x1> <x2>  the blocks along a row (short ids), e.g. to measure a river's width for a build
ServerEvents.commandRegistry(event => {
  const { commands: Commands, arguments: Arguments } = event
  let tftRun = (ctx, radius) => {
    let tftLevel = ctx.source.level
    let tftOrigin = Java.loadClass('net.minecraft.core.BlockPos').containing(ctx.source.position)
    let tftFound = []
    for (let dx = -radius; dx <= radius; dx++) {
      for (let dz = -radius; dz <= radius; dz++) {
        for (let dy = -6; dy <= 8; dy++) {
          let tftPos = tftOrigin.offset(dx, dy, dz)
          let tftState = tftLevel.getBlockState(tftPos)
          if (!String(tftState.getBlock().getDescriptionId()).includes('.log.')) continue
          let tftBelow = String(tftLevel.getBlockState(tftPos.below()).getBlock().getDescriptionId())
          if (tftBelow.includes('.log.') || tftBelow.includes('.wood.')) continue
          tftFound.push([dx * dx + dz * dz + dy * dy, tftPos.getX() + ' ' + tftPos.getY() + ' ' + tftPos.getZ() + ' '
            + tftState.getBlock().getDescriptionId()])
        }
      }
    }
    tftFound.sort((a, b) => a[0] - b[0])
    let tftOut = tftFound.slice(0, 5).map(f => f[1]).join(' | ')
    ctx.source.sendSystemMessage(Text.of('[TR-TREE] ' + (tftOut || 'no tree base within ' + radius)))
    return 1
  }
  event.register(Commands.literal('trfindtree').requires(src => src.hasPermission(2))
    .executes(ctx => tftRun(ctx, 16))
    .then(Commands.argument('radius', Arguments.INTEGER.create(event)).executes(ctx => tftRun(ctx, Arguments.INTEGER.getResult(ctx, 'radius')))))
  event.register(Commands.literal('trrow').requires(src => src.hasPermission(2))
    .then(Commands.argument('y', Arguments.INTEGER.create(event))
      .then(Commands.argument('z', Arguments.INTEGER.create(event))
        .then(Commands.argument('x1', Arguments.INTEGER.create(event))
          .then(Commands.argument('x2', Arguments.INTEGER.create(event)).executes(ctx => {
            let trrY = Arguments.INTEGER.getResult(ctx, 'y'), trrZ = Arguments.INTEGER.getResult(ctx, 'z')
            let trrA = Arguments.INTEGER.getResult(ctx, 'x1'), trrB = Arguments.INTEGER.getResult(ctx, 'x2')
            let trrOut = []
            for (let x = trrA; x <= trrB; x++) {
              let trrId = String(ctx.source.level.getBlockState(Java.loadClass('net.minecraft.core.BlockPos').containing(x, trrY, trrZ)).getBlock().getDescriptionId())
              trrOut.push(x + ':' + trrId.split('.').slice(2).join('/'))
            }
            ctx.source.sendSystemMessage(Text.of('[TR-ROW] ' + trrOut.join(' ')))
            return 1
          }))))))
})
