'''Точка входа: запуск игры и обработка команд.'''

from __future__ import annotations

from .constants import (
    COMMANDS,
    DIRECTIONS,
    ENTRANCE_ROOM_ID,
    NEED_DIRECTION_TEXT,
    NEED_ITEM_TEXT,
    QUIT_TEXT,
    TREASURE_ROOM_ID,
    UNKNOWN_COMMAND_TEXT,
    WELCOME_TEXT,
)
from .player_actions import get_input, move_player, show_inventory, take_item, use_item
from .utils import (
    attempt_open_treasure,
    build_world,
    describe_current_room,
    show_help,
    solve_puzzle,
)


# Функция для разбора команды пользователя и вызова соответствующего игрового действия
def process_command(game_state: dict[str, object], command_line: str) -> None:
    if game_state.get('game_over'):
        return

    parts = [p for p in command_line.strip().split() if p]
    if not parts:
        return

    command = parts[0].lower()
    arg = ' '.join(parts[1:]).strip().lower() if len(parts) > 1 else ''

    if command in DIRECTIONS:
        move_player(game_state, command)
        return

    match command:
        case 'look':
            describe_current_room(game_state)
        case 'inventory':
            show_inventory(game_state)
        case 'go':
            if not arg:
                print(NEED_DIRECTION_TEXT)
                return
            move_player(game_state, arg)
        case 'take':
            if not arg:
                print(NEED_ITEM_TEXT)
                return
            take_item(game_state, arg)
        case 'use':
            if not arg:
                print(NEED_ITEM_TEXT)
                return
            use_item(game_state, arg)
        case 'solve':
            if game_state.get('current_room') == TREASURE_ROOM_ID:
                attempt_open_treasure(game_state)
            else:
                solve_puzzle(game_state)
        case 'help':
            show_help(COMMANDS)
        case 'quit' | 'exit':
            game_state['game_over'] = True
            print(QUIT_TEXT)
        case _:
            print(UNKNOWN_COMMAND_TEXT)


# Функция для запуска игры, инициализации состояния и управления основным игровым циклом
def main() -> None:
    game_state: dict[str, object] = {
        'player_inventory': [],
        'current_room': ENTRANCE_ROOM_ID,
        'game_over': False,
        'steps_taken': 0,
        'world': build_world(),
    }

    print(WELCOME_TEXT)
    describe_current_room(game_state)

    while not game_state.get('game_over'):
        command_line = get_input('> ')
        process_command(game_state, command_line)


if __name__ == '__main__':
    main()