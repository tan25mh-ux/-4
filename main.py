def on_block_broken_gold():
    agent.collect_all()
    Выбрать_блок()
blocks.on_block_broken(GOLD_BLOCK, on_block_broken_gold)

def on_block_placed_granite():
    if Блоки == 1:
        player.say("Угадал")
    else:
        player.say("Проиграл")
blocks.on_block_placed(GRANITE, on_block_placed_granite)

def on_block_broken_granite():
    agent.collect_all()
    Выбрать_блок()
blocks.on_block_broken(GRANITE, on_block_broken_granite)

def on_block_broken_diorite():
    agent.collect_all()
    Выбрать_блок()
blocks.on_block_broken(DIORITE, on_block_broken_diorite)

def on_block_placed_gold():
    if Блоки == 3:
        player.say("Угадал")
    else:
        player.say("Проиграл")
blocks.on_block_placed(GOLD_BLOCK, on_block_placed_gold)

def on_block_placed_diorite():
    if Блоки == 2:
        player.say("Угадал")
    else:
        player.say("Проиграл")
blocks.on_block_placed(DIORITE, on_block_placed_diorite)

def on_on_chat():
    pass
player.on_chat("run", on_on_chat)

def on_on_chat2():
    Выбрать_блок()
player.on_chat("1", on_on_chat2)

def Выбрать_блок():
    global Блоки
    Блоки = randint(1, 3)
    if Блоки == 1:
        agent.drop(FORWARD, 1, 1)
    if Блоки == 2:
        agent.drop(FORWARD, 2, 1)
    if Блоки == 3:
        agent.drop(FORWARD, 3, 1)
Блоки = 0
agent.teleport(world(-10, 0, -59), WEST)
agent.set_item(GRANITE, 1, 1)
agent.set_item(DIORITE, 1, 2)
agent.set_item(GOLD_BLOCK, 1, 3)