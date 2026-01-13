"""Player actions: movement, inventory management, puzzles, and win/lose conditions."""

from __future__ import annotations

from typing import Any

from .constants import ROOMS
from .utils import pseudo_random, random_event


def move_player(game_state: dict[str, Any], direction: str) -> None:
    """Move player if direction is available; otherwise print error."""
    if game_state.get("game_over"):
        print("Игра уже завершена.")
        return

    room_id = game_state["current_room"]
    room = ROOMS[room_id]
    exits: dict[str, str] = room["exits"]

    if direction not in exits:
        print("Нельзя пойти в этом направлении.")
        return

    # Проверка загадки на выход, если в комнате есть puzzle
    puzzle = room.get("puzzle")
    if puzzle and direction == "north" and room_id == "hall":
        print("Проход закрыт загадкой. Введите 'solve', чтобы попытаться решить.")
        return

    game_state["current_room"] = exits[direction]
    game_state["steps_taken"] = int(game_state.get("steps_taken", 0)) + 1

    # Случайные события при каждом перемещении
    random_event(game_state)

    # Ловушка в trap_room: шанс получить урон
    new_room = ROOMS[game_state["current_room"]]
    if new_room.get("trap"):
        _apply_trap(game_state)


def _apply_trap(game_state: dict[str, Any]) -> None:
    steps = int(game_state.get("steps_taken", 0))
    roll = pseudo_random(steps + 3, 10)  # 0..9
    if roll < 4:  # 40% шанс урона
        game_state["hp"] = int(game_state.get("hp", 3)) - 1
        print("Ловушка сработала! Вы получили урон (-1 hp).")
        if game_state["hp"] <= 0:
            print("Вы потеряли сознание. Поражение.")
            game_state["game_over"] = True
    else:
        print("Вы заметили механизм ловушки и избежали урона.")


def take_item(game_state: dict[str, Any], item: str) -> None:
    """Pick up item from current room into inventory."""
    if game_state.get("game_over"):
        print("Игра уже завершена.")
        return

    room = ROOMS[game_state["current_room"]]
    items: list[str] = room.get("items", [])

    if item not in items:
        print("Такого предмета здесь нет.")
        return

    items.remove(item)
    game_state["inventory"].append(item)
    print(f"Вы подобрали предмет: {item}")


def show_inventory(game_state: dict[str, Any]) -> None:
    """Print inventory."""
    inv = game_state.get("inventory", [])
    if not inv:
        print("Инвентарь пуст.")
        return
    print("Инвентарь:", ", ".join(inv))


def solve_puzzle(game_state: dict[str, Any]) -> None:
    """Solve puzzle in current room if present."""
    if game_state.get("game_over"):
        print("Игра уже завершена.")
        return

    room_id = game_state["current_room"]
    room = ROOMS[room_id]
    puzzle = room.get("puzzle")

    if not puzzle:
        print("Здесь нет загадки.")
        return

    prompt, answer = puzzle
    user_answer = input(f"{prompt}\n> ").strip().lower()
    if user_answer == str(answer).strip().lower():
        print("Верно! Проход открыт.")
        # Для простоты: снимаем puzzle, чтобы путь разблокировался
        room["puzzle"] = None
    else:
        print("Неверно.")


def attempt_open_treasure(game_state: dict[str, Any]) -> None:
    """Attempt to open treasure chest in treasure_room. Win conditions:
    - in inventory is 'key'; OR
    - solved library puzzle: in inventory is 'scroll' (как знак разгадки)
    """
    if game_state.get("game_over"):
        print("Игра уже завершена.")
        return

    if game_state["current_room"] != "treasure_room":
        print("Сундука здесь нет.")
        return

    inv: list[str] = game_state["inventory"]
    if "key" in inv or "scroll" in inv:
        print("Сундук открыт. Вы нашли сокровища. Победа!")
        game_state["game_over"] = True
        return

    print("Сундук заперт. Возможно, нужен ключ или разгадка.")


def quit_game(game_state: dict[str, Any]) -> None:
    """Exit the game."""
    game_state["game_over"] = True
    print("\nВыход из игры.")
