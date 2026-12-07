# Бронирование столиков

> **English.** A small Flask web app for booking tables in a restaurant. It is my graduation project for the Python course at IT Academy. Right now it has the database schema (users, halls, tables, bookings), Alembic migrations with demo data and a page that lists the halls with their tables. The booking flow itself is the next step.

Сайт для бронирования столиков в ресторане. Выпускной проект курса Python в IT Academy.

Проект в работе. Сейчас готовы схема базы данных, миграции с демо-данными и главная страница со списком залов. Сама запись на столик, регистрация и кабинет администратора — следующие шаги, под них в базе уже есть таблицы `users` и `bookings`.

## Что уже работает

- Главная страница показывает все залы ресторана: название, описание и общее число мест.
- У каждого зала — таблица столиков с номером и вместимостью, столики идут по порядку номеров.
- Схема базы описана моделями SQLAlchemy 2.0 (dataclass-стиль): пользователи, залы, столики, брони.
- Миграции Alembic создают таблицы и заполняют их демо-данными: 3 зала, 10 столиков, 42 места.

## Скриншот

![Главная страница со списком залов](docs/screenshot.png)

## Стек

- Python 3.14
- Flask 3, Jinja2
- SQLAlchemy 2, SQLite
- Alembic
- Pico CSS
- pytest

## Как запустить

Команды для Windows (PowerShell). Все команды выполняются из корня проекта: путь к базе `booking.db` относительный.

```powershell
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
alembic upgrade head
python -m flask --app booking.app run --debug
```

Сайт откроется по адресу http://127.0.0.1:5000/.

`alembic upgrade head` создаёт файл `booking.db` и наполняет его демо-данными. Без этого шага главная страница не откроется. Переменные окружения не нужны.

## Тесты

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest
```

Тесты проверяют главную страницу на временной базе и прогоняют миграции вперёд и назад.

## Структура проекта

```
booking/
  app.py            приложение Flask и маршрут главной страницы
  models.py         модели: User, Hall, DiningTable, Booking
  templates/        шаблоны Jinja2
migration/
  env.py            настройка Alembic
  versions/         миграции: создание таблиц и демо-данные
tests/              тесты pytest
docs/screenshot.png скриншот для README
alembic.ini         конфигурация Alembic
```
