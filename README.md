# Модуль «Курсы» для СУЭО

Backend-модуль «Курсы» для системы управления электронным обучением (СУЭО). Реализован на Django + Django REST Framework как отдельный, независимый компонент в составе многомодульного студенческого проекта сайта вуза — с собственными моделями, API и логикой доступа по ролям.

> Выпускная квалификационная работа: «Бэкенд-разработка модуля «Курсы» для Системы управления электронного обучения».

## Возможности

- Список курсов и детальная информация по курсу
- Последние добавленные курсы
- Материалы курса (видео, текст, PDF, тесты)
- Запись студентов на курс
- Заявки вольнослушателей на доступ к курсу и их модерация преподавателем/админом
- Разграничение прав по ролям: преподаватель, студент, вольнослушатель, администратор

## Роли и права доступа

| Роль | Просмотр курсов | Заявки | Управление заявками | Запись на курсы | Управление материалами |
|---|---|---|---|---|---|
| Преподаватель | ✅ | ❌ | ✅ | ❌ | ✅ |
| Студент | ✅ | ❌ | ❌ | ✅ | ❌ |
| Вольнослушатель | ✅ | ✅ | ❌ | ❌ | ❌ |
| Администратор | ✅ | ✅ | ✅ | ✅ | ✅ |

## Стек

- Python, Django
- Django REST Framework
- SQLite

## Структура проекта

```
coursemodule/
├── coursemodule/       # настройки проекта (settings, urls, wsgi/asgi)
├── courses/            # приложение модуля «Курсы»
│   ├── models.py       # User, Group, Year, Course, CourseModule,
│   │                   # CourseMaterial, CourseEnrollment,
│   │                   # CourseRequest, CourseArchive, CourseSettings
│   ├── views.py        # API-эндпоинты (курсы, материалы, записи, заявки)
│   ├── serializers.py  # сериализаторы DRF
│   ├── urls.py         # маршруты приложения
│   └── fixture/        # демо-данные
├── urls.py             # корневые маршруты + API пользователей
├── djangoreq/          # requirements.txt
└── manage.py
```

## API

Базовый префикс: `/api/`

| Метод | URL | Описание | Доступ |
|---|---|---|---|
| GET | `/api/courses/` | Список всех курсов | Открытый |
| GET | `/api/courses/last/` | Последние 3 курса | Открытый |
| GET | `/api/courses/<id>/` | Детали курса | Открытый |
| GET | `/api/courses/<id>/materials/` | Материалы курса | Авторизован |
| GET / POST | `/api/courses/<id>/enrollments/` | Записи на курс | Авторизован |
| GET / POST | `/api/courses/<id>/requests/` | Заявки вольнослушателей | Авторизован |
| PATCH | `/api/courses/requests/<id>/` | Одобрить/отклонить заявку | Преподаватель / админ |

Полное описание моделей, views и сериализаторов — в [`documentation/documentation.md`](documentation/documentation.md).

## Установка и запуск

**Требования:** Python 3.8+, pip

```bash
# 1. Клонировать репозиторий
git clone https://github.com/resassance/course-module.git
cd course-module/coursemodule

# 2. Создать и активировать виртуальное окружение
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate   # Linux / macOS

# 3. Установить зависимости
pip install -r djangoreq/requirements.txt

# 4. Применить миграции
python manage.py migrate

# 5. Запустить сервер разработки
python manage.py runserver
```

После запуска API доступен по адресу `http://127.0.0.1:8000/`.

## Автор

[resassance](https://github.com/resassance)
