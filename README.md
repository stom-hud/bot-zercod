# Telegram-бот для общих задач команды

Минимальный бот на Python (aiogram 3) и SQLite: общий список задач, добавление и выгрузка в CSV.

## Команды

| Команда    | Описание                          |
|-----------|------------------------------------|
| `/start`  | Приветствие и подсказка по командам |
| `/add`    | Добавить задачу: `/add Текст задачи` |
| `/list`   | Показать все задачи в чате         |
| `/list_csv` | Отправить файл CSV со списком задач |

## Установка и запуск

1. Клонируйте или скопируйте проект, перейдите в папку:
   ```bash
   cd bot-zercod
   ```

2. Создайте виртуальное окружение и установите зависимости:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Создайте бота в [@BotFather](https://t.me/BotFather), получите токен.

4. Задайте переменную окружения с токеном и запустите бота:
   ```bash
   set BOT_TOKEN=ваш_токен_от_BotFather
   python main.py
   ```

   Либо в одной строке (Windows PowerShell):
   ```powershell
   $env:BOT_TOKEN="ваш_токен"; python main.py
   ```

## Структура проекта

```
bot-zercod/
├── main.py           # Точка входа, запуск бота
├── config.py         # Настройки (токен, путь к БД)
├── requirements.txt
├── database/         # Работа с БД
│   ├── __init__.py
│   └── db.py         # SQLite: таблица tasks, добавление и чтение
├── handlers/         # Обработчики команд
│   ├── __init__.py
│   └── commands.py   # /start, /add, /list, /list_csv
└── keyboards/        # Клавиатуры (пока не используются)
    └── __init__.py
```

## База данных

- **SQLite**, файл по умолчанию: `tasks.db` (в текущей папке).
- Таблица `tasks`: `id`, `text`, `user`, `created_at`.

Путь к БД можно задать переменной окружения `DATABASE_PATH`.

## Требования

- Python 3.10+
- aiogram >= 3.4.0
# bot-zercod
