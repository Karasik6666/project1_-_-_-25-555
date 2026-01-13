# Лабиринт сокровищ

Консольная текстовая приключенческая игра: исследуйте лабиринт, собирайте предметы, решайте загадки и найдите сокровища.

## Установка

Требования: Python 3.11+ и Poetry.

```bash
poetry install
```

## Запуск

```bash
poetry run project
```

или через Makefile:

```bash
make install
make project
```

## Команды

- `help` — справка
- `look` — осмотреть комнату
- `inventory` — инвентарь
- `go <direction>` или `north/south/east/west` — перемещение
- `take <item>` — подобрать предмет
- `solve` — решить загадку / открыть сундук в сокровищнице
- `quit` — выход

## Разработка

Линтер:

```bash
make lint
```

Сборка:

```bash
make build
```
