"""Game constants: rooms map and command help."""

from __future__ import annotations

from typing import Final

COMMANDS: Final[dict[str, str]] = {
    "help": "показать справку по командам",
    "look": "осмотреть текущую комнату",
    "inventory": "показать инвентарь",
    "go <direction>": "перейти в направлении north/south/east/west",
    "north|south|east|west": "быстрое перемещение без 'go'",
    "take <item>": "подобрать предмет в комнате",
    "solve": "решить загадку (если есть) / попытаться открыть сундук в сокровищнице",
    "quit": "выйти из игры",
}

# Структура ROOMS:
# room_id: {
#   "description": str,
#   "exits": dict[direction, room_id],
#   "items": list[str],
#   "puzzle": tuple[prompt, answer] | None,
#   "trap": bool,  # комната-ловушка
# }
ROOMS: Final[dict[str, dict]] = {
    "entrance": {
        "description": "Вы стоите у входа в лабиринт. На полу лежит старый факел.",
        "exits": {"north": "hall", "east": "trap_room"},
        "items": ["torch"],
        "puzzle": None,
        "trap": False,
    },
    "hall": {
        "description": "Большой зал с пьедесталом. В камне выдолблены стрелки-указатели.",
        "exits": {"south": "entrance", "north": "treasure_room", "west": "armory"},
        "items": [],
        "puzzle": (
            'Дверь на север закрыта. Загадка: "Это число пятикратного шага: 2*5 = ?"',
            "10",
        ),
        "trap": False,
    },
    "armory": {
        "description": "Оружейная. Ржавые доспехи, но в углу блестит ключ.",
        "exits": {"east": "hall", "north": "library"},
        "items": ["key"],
        "puzzle": None,
        "trap": False,
    },
    "library": {
        "description": "Пыльная библиотека. На столе лежит свиток с подсказкой.",
        "exits": {"south": "armory"},
        "items": ["scroll"],
        "puzzle": (
            'В свитке написано: "Что растёт, когда его съедают?" (одно слово).',
            "резонанс",
        ),
        "trap": False,
    },
    "trap_room": {
        "description": 'Тесная комната. На стене надпись: "Осторожно — ловушка".',
        "exits": {"west": "entrance"},
        "items": [],
        "puzzle": None,
        "trap": True,
    },
    "treasure_room": {
        "description": "Сокровищница. В центре стоит сундук с древними замками.",
        "exits": {"south": "hall"},
        "items": ["treasure_chest"],
        "puzzle": None,
        "trap": False,
    },
}
