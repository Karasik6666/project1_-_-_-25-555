'''Константы игры: комнаты, предметы, тексты и настройки'''

from __future__ import annotations

# Допустимые направления перемещения игрока между комнатами игрового мира
DIRECTIONS: tuple[str, ...] = ('north', 'south', 'east', 'west')


# Идентификаторы ключевых комнат игрового мира
ENTRANCE_ROOM_ID = 'entrance'
TRAP_ROOM_ID = 'trap_room'
TREASURE_ROOM_ID = 'treasure_room'


# Константы, обозначающие игровые предметы
ITEM_TORCH = 'torch'
ITEM_SWORD = 'sword'
ITEM_BRONZE_BOX = 'bronze_box'
ITEM_RUSTY_KEY = 'rusty_key'
ITEM_TREASURE_CHEST = 'treasure_chest'
ITEM_TREASURE_KEY = 'treasure_key'
ITEM_COIN = 'coin'


# Текстовые константы пользовательского интерфейса
WELCOME_TEXT = 'Добро пожаловать в Лабиринт сокровищ!'
GAME_OVER_TEXT = 'Игра уже завершена.'
INVENTORY_EMPTY_TEXT = 'Инвентарь пуст.'
NO_ITEM_HERE_TEXT = 'Такого предмета здесь нет.'
NO_ITEM_IN_INV_TEXT = 'У вас нет такого предмета.'
CANNOT_GO_TEXT = 'Нельзя пойти в этом направлении.'
LOCKED_DOOR_TEXT = 'Дверь заперта. Нужен ключ, чтобы пройти дальше.'
OPEN_DOOR_WITH_KEY_TEXT = (
    'Вы используете найденный ключ, чтобы открыть путь '
    'в комнату сокровищ.'
)
HEAVY_CHEST_TEXT = 'Вы не можете поднять сундук, он слишком тяжелый.'
OPEN_CHEST_BY_KEY_TEXT = 'Вы применяете ключ, и замок щёлкает. Сундук открыт!'
VICTORY_TEXT = 'В сундуке сокровище! Вы победили!'
QUIT_TEXT = 'Выход из игры.'
UNKNOWN_COMMAND_TEXT = 'Неизвестная команда. Введите help для списка команд.'
NEED_DIRECTION_TEXT = 'Укажите направление, например: go north'
NEED_ITEM_TEXT = 'Укажите предмет, например: take torch'
NO_PUZZLES_TEXT = 'Здесь нет загадок.'
NO_CHEST_TEXT = 'Здесь нет сундука.'
CHEST_LOCKED_HINT_TEXT = 'Сундук заперт. Похоже, нужен ключ или решение загадки.'
STEP_LIGHT_TEXT = 'Стало светлее.'
SWORD_CONFIDENCE_TEXT = 'Вы чувствуете уверенность.'
BOX_OPEN_TEXT = 'Вы открыли шкатулку.'
UNKNOWN_ITEM_USE_TEXT = 'Вы не знаете, как использовать этот предмет.'
CHEST_OPENED_TEXT = 'Замки поддаются. Сундук открыт.'
RETRY_TEXT = 'Неверно. Попробуйте снова.'
ANSWER_OK_TEXT = 'Ответ верный.'
PUZZLE_HINT_TEXT = 'Кажется, здесь есть загадка (используйте команду solve).'
ASK_CODE_TEXT = 'Ввести код? (да/нет): '
STEP_BACK_TEXT = 'Вы отступаете от сундука.'


# Справочник доступных команд и их описаний
COMMANDS: dict[str, str] = {
    'go <direction>': 'перейти в направлении (north/south/east/west)',
    'north': 'перейти на север (без использования команды go)',
    'south': 'перейти на юг (без использования команды go)',
    'east': 'перейти на восток (без использования команды go)',
    'west': 'перейти на запад (без использования команды go)',
    'look': 'осмотреть текущую комнату',
    'take <item>': 'поднять предмет',
    'use <item>': 'использовать предмет из инвентаря',
    'inventory': 'показать инвентарь игрока',
    'solve': 'попытаться решить загадку в комнате',
    'help': 'показать справку по доступным командам',
    'quit': 'завершить игру',
}


# Параметры детерминированного псевдослучайного генератора
PRNG_SIN_MULTIPLIER = 12.9898
PRNG_SCALE = 43758.5453

EVENT_TRIGGER_MODULO = 10
EVENT_TYPES_COUNT = 3

TRAP_DAMAGE_MODULO = 10
TRAP_DEATH_THRESHOLD = 3

# Смещения seed для детерминированных событий (чтобы не было магических чисел)
TRAP_LOSE_ITEM_SEED_OFFSET = 11
TRAP_DAMAGE_SEED_OFFSET = 3
EVENT_TYPE_SEED_OFFSET = 7


# Описание игрового мира
ROOMS: dict[str, dict[str, object]] = {
    'entrance': {
        'description': (
            'Вы в темном входе лабиринта. Стены покрыты мхом. '
            'На полу лежит старый факел.'
        ),
        'exits': {'north': 'hall', 'east': 'trap_room'},
        'items': [ITEM_TORCH],
        'puzzle': None,
        'trap': False,
    },
    'hall': {
        'description': 'Большой зал с эхом. По центру стоит пьедестал.',
        'exits': {'south': 'entrance', 'west': 'library', 'north': TREASURE_ROOM_ID},
        'items': [],
        'puzzle': {
            'question': 'Что было «завтра», а будет «вчера»?',
            'answer': 'сегодня',
            'reward': ITEM_SWORD,
        },
        'trap': False,
    },
    'trap_room': {
        'description': (
            'Комната с хитрой плиточной поломкой. На стене видна надпись: '
            '\'Осторожно — ловушка\'.'
        ),
        'exits': {'west': 'entrance'},
        'items': [ITEM_RUSTY_KEY],
        'puzzle': {
            'question': (
                'Система плит активна. Чтобы пройти, назовите слово '
                '\'шаг\' три раза подряд (введите \'шаг шаг шаг\')'
            ),
            'answer': 'шаг шаг шаг',
            'reward': None,
        },
        'trap': True,
    },
    'library': {
        'description': (
            'Пыльная библиотека. На полках старые свитки. '
            'Где-то здесь может быть ключ от сокровищницы.'
        ),
        'exits': {'east': 'hall', 'north': 'armory'},
        'items': [],
        'puzzle': {
            'question': (
                'Кто утром ходит на четырёх ногах, '
                'днём — на двух, а вечером — на трёх?'
            ),
            'answer': 'человек',
            'reward': ITEM_TREASURE_KEY,
        },
        'trap': False,
    },
    'armory': {
        'description': (
            'Старая оружейная комната. На стене висит меч, рядом — '
            'небольшая бронзовая шкатулка.'
        ),
        'exits': {'south': 'library'},
        'items': [ITEM_BRONZE_BOX],
        'puzzle': {
            'question': 'Назови ее по имени и она исчезнет',
            'answer': 'тишина',
            'reward': None,
        },
        'trap': False,
    },
    'treasure_room': {
        'description': (
            'Комната с массивным сундуком. Дверь заперта — '
            'для доступа требуется особый ключ.'
        ),
        'exits': {'south': 'hall'},
        'items': [ITEM_TREASURE_CHEST],
        'puzzle': {
            'question': 'Что было «завтра», а будет «вчера»?',
            'answer': 'сегодня',
            'reward': None,
        },
        'trap': False,
    },
}