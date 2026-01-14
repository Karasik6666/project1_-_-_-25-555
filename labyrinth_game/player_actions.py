'''Действия игрока: перемещение, инвентарь, предметы'''

from __future__ import annotations

from .constants import (
    BOX_OPEN_TEXT,
    CANNOT_GO_TEXT,
    DIRECTIONS,
    GAME_OVER_TEXT,
    HEAVY_CHEST_TEXT,
    INVENTORY_EMPTY_TEXT,
    ITEM_BRONZE_BOX,
    ITEM_RUSTY_KEY,
    ITEM_SWORD,
    ITEM_TORCH,
    ITEM_TREASURE_CHEST,
    LOCKED_DOOR_TEXT,
    NO_ITEM_HERE_TEXT,
    NO_ITEM_IN_INV_TEXT,
    OPEN_DOOR_WITH_KEY_TEXT,
    STEP_LIGHT_TEXT,
    SWORD_CONFIDENCE_TEXT,
    TREASURE_ROOM_ID,
    UNKNOWN_ITEM_USE_TEXT,
)
from .utils import describe_current_room, random_event


# Функция для ввода и нормализации пользовательских данных
def get_input(prompt: str = '> ') -> str:
    try:
        return input(prompt).strip().lower()
    except (KeyboardInterrupt, EOFError):
        print('\nВыход из игры.')
        return 'quit'


# Функция для вывода инвентаря игрока на экран
def show_inventory(game_state: dict[str, object]) -> None:
    inventory = game_state.get('player_inventory', [])
    if not isinstance(inventory, list) or not inventory:
        print(INVENTORY_EMPTY_TEXT)
        return
    print('Инвентарь:', ', '.join(str(x) for x in inventory))


# Функция для подбора предмета из текущей комнаты и добавления его в инвентарь
def take_item(game_state: dict[str, object], item_name: str) -> None:
    if game_state.get('game_over'):
        print(GAME_OVER_TEXT)
        return

    world = game_state.get('world')
    if not isinstance(world, dict):
        return

    current_room_id = str(game_state.get('current_room', ''))
    room = world.get(current_room_id, {})
    if not isinstance(room, dict):
        return

    items = room.get('items', [])
    if not isinstance(items, list):
        return

    if item_name == ITEM_TREASURE_CHEST:
        print(HEAVY_CHEST_TEXT)
        return

    if item_name not in items:
        print(NO_ITEM_HERE_TEXT)
        return

    items.remove(item_name)
    inventory = game_state.setdefault('player_inventory', [])
    if isinstance(inventory, list):
        inventory.append(item_name)
    print(f'Вы подняли: {item_name}')


# Функция для использования предмета из инвентаря
def use_item(game_state: dict[str, object], item_name: str) -> None:
    if game_state.get('game_over'):
        print(GAME_OVER_TEXT)
        return

    inventory = game_state.get('player_inventory', [])
    if not isinstance(inventory, list) or item_name not in inventory:
        print(NO_ITEM_IN_INV_TEXT)
        return

    if item_name == ITEM_TORCH:
        print(STEP_LIGHT_TEXT)
        return

    if item_name == ITEM_SWORD:
        print(SWORD_CONFIDENCE_TEXT)
        return

    if item_name == ITEM_BRONZE_BOX:
        print(BOX_OPEN_TEXT)
        if ITEM_RUSTY_KEY not in inventory:
            inventory.append(ITEM_RUSTY_KEY)
        return

    print(UNKNOWN_ITEM_USE_TEXT)


# Функция для перемещения игрока между комнатами
def move_player(game_state: dict[str, object], direction: str) -> None:
    if game_state.get('game_over'):
        print(GAME_OVER_TEXT)
        return

    if direction not in DIRECTIONS:
        print(CANNOT_GO_TEXT)
        return

    world = game_state.get('world')
    if not isinstance(world, dict):
        return

    current_room_id = str(game_state.get('current_room', ''))
    room = world.get(current_room_id, {})
    if not isinstance(room, dict):
        return

    exits = room.get('exits', {})
    if not isinstance(exits, dict) or direction not in exits:
        print(CANNOT_GO_TEXT)
        return

    next_room_id = str(exits[direction])

    if next_room_id == TREASURE_ROOM_ID:
        inventory = game_state.get('player_inventory', [])
        if not isinstance(inventory, list) or ITEM_RUSTY_KEY not in inventory:
            print(LOCKED_DOOR_TEXT)
            return
        print(OPEN_DOOR_WITH_KEY_TEXT)

    game_state['current_room'] = next_room_id
    game_state['steps_taken'] = int(game_state.get('steps_taken', 0)) + 1

    describe_current_room(game_state)
    random_event(game_state)