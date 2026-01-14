'''Вспомогательные функции: вывод комнат, псевдослучайность, события и ловушки'''

from __future__ import annotations

import math

from .constants import (
    ANSWER_OK_TEXT,
    ASK_CODE_TEXT,
    CHEST_LOCKED_HINT_TEXT,
    CHEST_OPENED_TEXT,
    COMMANDS,
    EVENT_TRIGGER_MODULO,
    EVENT_TYPE_SEED_OFFSET,
    EVENT_TYPES_COUNT,
    GAME_OVER_TEXT,
    ITEM_COIN,
    ITEM_SWORD,
    ITEM_TORCH,
    ITEM_TREASURE_CHEST,
    ITEM_TREASURE_KEY,
    LOCKED_DOOR_TEXT,
    NO_CHEST_TEXT,
    NO_PUZZLES_TEXT,
    OPEN_CHEST_BY_KEY_TEXT,
    PRNG_SCALE,
    PRNG_SIN_MULTIPLIER,
    PUZZLE_HINT_TEXT,
    RETRY_TEXT,
    ROOMS,
    STEP_BACK_TEXT,
    TRAP_DAMAGE_MODULO,
    TRAP_DAMAGE_SEED_OFFSET,
    TRAP_DEATH_THRESHOLD,
    TRAP_LOSE_ITEM_SEED_OFFSET,
    TRAP_ROOM_ID,
    TREASURE_ROOM_ID,
    VICTORY_TEXT,
)


# Функция для построения изменяемой копии комнат для текущей игровой сессии
def build_world() -> dict[str, dict[str, object]]:
    world: dict[str, dict[str, object]] = {}
    for room_id, room in ROOMS.items():
        src_room = room if isinstance(room, dict) else {}
        world[room_id] = {
            'description': str(src_room.get('description', '')),
            'exits': dict(src_room.get('exits', {})),
            'items': list(src_room.get('items', [])),
            'puzzle': dict(src_room['puzzle']) if src_room.get('puzzle') else None,
            'trap': bool(src_room.get('trap', False)),
        }
    return world


# Функция для вывода справки по доступным командам игры
def show_help(commands: dict[str, str] | None = None) -> None:
    commands = commands or COMMANDS
    print('\nДоступные команды:')
    for cmd, desc in commands.items():
        print(f'  {cmd:<16} {desc}')


# Функция для вывода информации о текущей комнате
def describe_current_room(game_state: dict[str, object]) -> None:
    room_id = str(game_state.get('current_room', ''))
    world = game_state.get('world', {})
    if not isinstance(world, dict):
        return

    room = world.get(room_id, {})
    if not isinstance(room, dict):
        return

    print(f'\n== {room_id.upper()} ==')
    print(room.get('description', ''))

    items = room.get('items', [])
    if isinstance(items, list) and items:
        print(f'Заметные предметы: {", ".join(str(x) for x in items)}')

    exits = room.get('exits', {})
    if isinstance(exits, dict):
        exits_list = sorted(str(x) for x in exits.keys())
    else:
        exits_list = []
    exits_text = ', '.join(exits_list) if exits_list else 'нет'
    print(f'Выходы: {exits_text}')

    if room.get('puzzle'):
        print(PUZZLE_HINT_TEXT)


# Функция для генерации детерминированного псевдослучайного числа
# по заданному seed и modulo
def pseudo_random(seed: int, modulo: int) -> int:
    if modulo <= 0:
        raise ValueError('modulo must be positive')

    x = math.sin(seed * PRNG_SIN_MULTIPLIER) * PRNG_SCALE
    fraction = x - math.floor(x)
    return int(fraction * modulo)


# Функция для обработки срабатывания ловушки (потеря предмета или завершение игры)
def trigger_trap(game_state: dict[str, object]) -> None:
    print('Ловушка активирована! Пол стал дрожать...')

    inventory = game_state.get('player_inventory', [])
    steps = int(game_state.get('steps_taken', 0))

    if isinstance(inventory, list) and inventory:
        idx = pseudo_random(steps + TRAP_LOSE_ITEM_SEED_OFFSET, len(inventory))
        lost_item = inventory.pop(idx)
        print(f'Вы теряете предмет: {lost_item}')
        return

    roll = pseudo_random(steps + TRAP_DAMAGE_SEED_OFFSET, TRAP_DAMAGE_MODULO)
    if roll < TRAP_DEATH_THRESHOLD:
        print('Вы не успели среагировать. Это было смертельно опасно.')
        game_state['game_over'] = True
        return

    print('Вам удалось уцелеть и отойти от опасного места.')


# Функция для нормализации строки (без дополнительных импортов)
def _normalize_one(value: object) -> str:
    text = str(value).strip().lower()

    # Заменяем управляющие символы на пробел
    text = text.replace('\t', ' ').replace('\n', ' ').replace('\r', ' ')

    # Удаляем пунктуацию и скобки, чтобы 'шаг, шаг, шаг' распознавался как 'шаг шаг шаг'
    punctuation = '.,;:!?\"\'()[]{}«»'
    cleaned_chars: list[str] = []
    for ch in text:
        cleaned_chars.append(' ' if ch in punctuation else ch)

    cleaned = ''.join(cleaned_chars)
    return ' '.join(cleaned.split())


# Функция для формирования множества допустимых нормализованных ответов на загадку
# Важно: строго учитываем структуру ROOMS[*]['puzzle']['answer'] (строка или список)
def _expected_answer_set(answer: object) -> set[str]:
    if isinstance(answer, list):
        return {_normalize_one(a) for a in answer}
    return {_normalize_one(answer)}


# Функция для проверки ответа на загадку в текущей комнате и выдачи награды при успехе
def solve_puzzle(game_state: dict[str, object]) -> None:
    if game_state.get('game_over'):
        print(GAME_OVER_TEXT)
        return

    room_id = str(game_state.get('current_room', ''))
    world = game_state.get('world', {})
    if not isinstance(world, dict):
        return

    room = world.get(room_id, {})
    if not isinstance(room, dict):
        return

    puzzle = room.get('puzzle')
    if not isinstance(puzzle, dict):
        print(NO_PUZZLES_TEXT)
        return

    expected_answers = _expected_answer_set(puzzle.get('answer'))
    user_answer_raw = input(f'{puzzle.get("question", "")}\nВаш ответ: ')
    user_answer = _normalize_one(user_answer_raw)

    if user_answer not in expected_answers:
        print(RETRY_TEXT)
        if room_id == TRAP_ROOM_ID:
            trigger_trap(game_state)
        return

    print(ANSWER_OK_TEXT)
    reward = puzzle.get('reward')
    room['puzzle'] = None

    if reward:
        inventory = game_state.setdefault('player_inventory', [])
        if isinstance(inventory, list):
            inventory.append(str(reward))
        print(f'Вы получили награду: {reward}')


# Функция для попытки открытия сундука в комнате сокровищ
def attempt_open_treasure(game_state: dict[str, object]) -> None:
    if game_state.get('game_over'):
        print(GAME_OVER_TEXT)
        return

    room_id = str(game_state.get('current_room', ''))
    world = game_state.get('world', {})
    if not isinstance(world, dict):
        return

    room = world.get(room_id, {})
    if not isinstance(room, dict):
        return

    inventory = game_state.get('player_inventory', [])
    if not isinstance(inventory, list):
        inventory = []

    items = room.get('items', [])
    if (
        room_id != TREASURE_ROOM_ID
        or not isinstance(items, list)
        or ITEM_TREASURE_CHEST not in items
        ):
        print(NO_CHEST_TEXT)
        return

    if ITEM_TREASURE_KEY in inventory:
        print(OPEN_CHEST_BY_KEY_TEXT)
        items.remove(ITEM_TREASURE_CHEST)
        print(VICTORY_TEXT)
        game_state['game_over'] = True
        return

    print(CHEST_LOCKED_HINT_TEXT)
    choice = input(ASK_CODE_TEXT).strip().lower()
    if choice != 'да':
        print(STEP_BACK_TEXT)
        return

    puzzle = room.get('puzzle')
    if not isinstance(puzzle, dict):
        print(LOCKED_DOOR_TEXT)
        return

    expected_answers = _expected_answer_set(puzzle.get('answer'))
    code_raw = input(f'{puzzle.get("question", "")}\nВаш ответ: ')
    code = _normalize_one(code_raw)

    if code in expected_answers:
        items.remove(ITEM_TREASURE_CHEST)
        print(CHEST_OPENED_TEXT)
        print(VICTORY_TEXT)
        game_state['game_over'] = True
        return

    print(RETRY_TEXT)


# Функция для обработки случайных событий после перемещения игрока
def random_event(game_state: dict[str, object]) -> None:
    if game_state.get('game_over'):
        print(GAME_OVER_TEXT)
        return

    steps = int(game_state.get('steps_taken', 0))
    if pseudo_random(steps, EVENT_TRIGGER_MODULO) != 0:
        return

    event_type = pseudo_random(steps + EVENT_TYPE_SEED_OFFSET, EVENT_TYPES_COUNT)

    world = game_state.get('world', {})
    if not isinstance(world, dict):
        return

    room_id = str(game_state.get('current_room', ''))
    room = world.get(room_id, {})
    if not isinstance(room, dict):
        return

    inventory = game_state.get('player_inventory', [])
    if not isinstance(inventory, list):
        inventory = []

    if event_type == 0:
        items = room.setdefault('items', [])
        if isinstance(items, list):
            items.append(ITEM_COIN)
        print('Случайное событие: вы заметили на полу монету (coin).')
        return

    if event_type == 1:
        print('Случайное событие: вы слышите шорох.')
        if ITEM_SWORD in inventory:
            print('Вы уверенно сжимаете меч и отпугиваете существо.')
        return

    if room_id == TRAP_ROOM_ID and ITEM_TORCH not in inventory:
        print('Случайное событие: слишком темно — вы рискуете задеть механизм.')
        trigger_trap(game_state)
        return

    print('Случайное событие: тишина. Ничего не произошло.')