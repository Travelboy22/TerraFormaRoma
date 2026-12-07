// TerraFormaRoma, by Travelboy22.
// DEBUG probe (2026-12-07): why Create water wheels that touch each other stop. Command (op):
//   /wwprobe <pos>
// It logs (kubejs/server.log, tag [TR-WW]) and tells the player: the wheel's block entity, its six neighbours with
// their fluid and flow vector, the generated speed before and after Create recomputes the flow score, and the NBT.
ServerEvents.commandRegistry(event => {
  const { commands: Commands, arguments: Arguments } = event
  event.register(Commands.literal('wwprobe')
    .requires(src => src.hasPermission(2))
    .then(Commands.argument('pos', Arguments.BLOCK_POS.create(event))
      .executes(ctx => {
        let wwOut = ''
        try {
          let wwPos = Arguments.BLOCK_POS.getResult(ctx, 'pos')
          let wwLevel = ctx.source.level
          let wwBe = wwLevel.getBlockEntity(wwPos)
          wwOut = 'state=' + wwLevel.getBlockState(wwPos) + ' be=' + (wwBe ? String(wwBe) : 'none')
          if (wwBe) {
            wwOut += ' removed=' + wwBe.isRemoved() + ' genBefore=' + wwBe.getGeneratedSpeed() + ' speed=' + wwBe.getSpeed()
            let wwDirs = Java.loadClass('net.minecraft.core.Direction').values()
            for (let wwD of wwDirs) {
              let wwP = wwPos.relative(wwD)
              wwOut += ' | ' + wwD + ': ' + wwLevel.getBlockState(wwP).getBlock().getDescriptionId()
                + ' fluid=' + wwLevel.getFluidState(wwP) + ' flow=' + wwBe.getFlowVectorAtPosition(wwP)
            }
            wwBe.determineAndApplyFlowScore()
            wwOut += ' || genAfter=' + wwBe.getGeneratedSpeed() + ' speedAfter=' + wwBe.getSpeed()
            wwOut += ' nbt=' + wwBe.saveWithoutMetadata(wwLevel.registryAccess())
          }
        } catch (err) {
          wwOut += ' probe error: ' + err
        }
        console.info('[TR-WW] ' + wwOut)
        ctx.source.sendSystemMessage(Text.of('[TR-WW] ' + wwOut))
        return 1
      })))
})
