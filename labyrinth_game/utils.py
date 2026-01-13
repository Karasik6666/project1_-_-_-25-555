"""Utility helpers: rendering, deterministic pseudo-random, and random events."""

from __future__ import annotations

from typing import Any

from .constants import COMMANDS, ROOMS


def describe_current_room(game_state: dict[str, Any]) -> None:
    """Print current room title, description, exits and visible items."""
    room_id = game_state["current_room"]
    room = ROOMS[room_id]

    print(f"\n== {room_id.upper()} ==")
    print(room["description"])

    exits = ", ".join(sorted(room["exits"].keys()))
    print(f"Выходы: {exits if exits else 'нет'}")

    items = room.get("items", [])
    if items:
        print(f"Предметы в комнате: {', '.join(items)}")


def show_help() -> None:
    """Print available commands."""
    print("\nДоступные команды:")
    for cmd, desc in COMMANDS.items():
        print(f"  {cmd:<16} — {desc}")


def pseudo_random(seed: int, modulo: int) -> int:
    """Return deterministic pseudo-random value in [0, modulo).

    Требование задания: использовать модуль math не обязательно, но допускается.
    Здесь реализован простой LCG, чтобы поведение было детерминированным для тестов.
    """
    if modulo <= 0:
        raise ValueError("modulo must be positive")
    # параметры LCG
    a = 1103515245
    c = 12345
    m = 2**31
    return ((a * seed + c) % m) % modulo


def random_event(game_state: dict[str, Any]) -> None:
    """Trigger low-probability random events based on steps_taken.

    События:
    - находка coin
    - потеря torch (если есть)
    - лечение: +1 hp (до max_hp)
    """
    steps = int(game_state.get("steps_taken", 0))
    # вероятность события: 1/10
    if pseudo_random(steps, 10) != 0:
        return

    event_type = pseudo_random(steps + 7, 3)  # 0..2
    inventory: list[str] = game_state["inventory"]

    if event_type == 0:
        print("Случайное событие: вы нашли монетку (coin).")
        inventory.append("coin")
    elif event_type == 1:
        if "torch" in inventory:
            inventory.remove("torch")
            print("Случайное событие: факел (torch) погас и рассыпался в пепел.")
        else:
            print("Случайное событие: холодный сквозняк. Ничего не произошло.")
    else:
        hp = int(game_state.get("hp", 3))
        max_hp = int(game_state.get("max_hp", 3))
        if hp < max_hp:
            game_state["hp"] = hp + 1
            print("Случайное событие: вы перевязали рану и восстановили 1 hp.")
        else:
            print("Случайное событие: вы чувствуете прилив сил, но вы и так в форме.")
