# Django News Project

Учебный проект на Django: сайт новостей с возможностью управления записями через админ-панель.

## 🚀 Функционал
- Создание, редактирование и удаление новостей через админку.
- Фильтрация и поиск новостей в админ-панели.
- Отображение списка новостей и их деталей на сайте.

## 🛠 Стек технологий
- Python 3.13
- Django 5.x
- SQLite (по умолчанию)
- HTML / CSS (Bootstrap)

## 📦 Установка и запуск локально

```bash
# Клонировать репозиторий
git clone https://github.com/<username>/<repo>.git
cd <repo>

# Создать виртуальное окружение
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# Установить зависимости
pip install -r requirements.txt

# Применить миграции
python manage.py migrate

# Создать суперпользователя (по желанию)
python manage.py createsuperuser

# Запустить сервер
python manage.py runserver
