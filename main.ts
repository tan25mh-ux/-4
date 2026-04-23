blocks.onBlockBroken(GOLD_BLOCK, function () {
    agent.collectAll()
    Выбрать_блок()
})
blocks.onBlockPlaced(GRANITE, function () {
    if (Блоки == 1) {
        player.say("Угадал")
    } else {
        player.say("Проиграл")
    }
})
blocks.onBlockBroken(GRANITE, function () {
    agent.collectAll()
    Выбрать_блок()
})
blocks.onBlockBroken(DIORITE, function () {
    agent.collectAll()
    Выбрать_блок()
})
blocks.onBlockPlaced(GOLD_BLOCK, function () {
    if (Блоки == 3) {
        player.say("Угадал")
    } else {
        player.say("Проиграл")
    }
})
blocks.onBlockPlaced(DIORITE, function () {
    if (Блоки == 2) {
        player.say("Угадал")
    } else {
        player.say("Проиграл")
    }
})
player.onChat("run", function () {
	
})
player.onChat("1", function () {
    Выбрать_блок()
})
function Выбрать_блок () {
    Блоки = randint(1, 3)
    if (Блоки == 1) {
        agent.drop(FORWARD, 1, 1)
    }
    if (Блоки == 2) {
        agent.drop(FORWARD, 2, 1)
    }
    if (Блоки == 3) {
        agent.drop(FORWARD, 3, 1)
    }
}
let Блоки = 0
agent.teleport(world(-10, 0, -59), WEST)
agent.setItem(GRANITE, 1, 1)
agent.setItem(DIORITE, 1, 2)
agent.setItem(GOLD_BLOCK, 1, 3)
