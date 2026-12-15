# API-контракт

Base URL: `/api/v1`. Интерактивная OpenAPI-документация: `/docs`, ReDoc: `/redoc`.
Сервисные проверки находятся вне versioned API: `/health/live` и `/health/ready`.

## Общие правила

- JSON в UTF-8.
- UUID передаются строками, даты — ISO 8601 с timezone.
- Для защищённых маршрутов: `Authorization: Bearer <access_token>`.
- Каждый ответ содержит `X-Request-ID`. Клиент может передать свой ID для трассировки.
- Ошибки имеют один формат:

```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Group not found",
    "field": null,
    "details": null
  },
  "request_id": "uuid"
}
```

Коды: `VALIDATION_ERROR`, `AUTHENTICATION_REQUIRED`, `FORBIDDEN`, `NOT_FOUND`, `CONFLICT`, `SERVICE_UNAVAILABLE`, `INTERNAL_SERVER_ERROR`.

## Системные маршруты

| Метод | Путь | Назначение |
|---|---|---|
| GET | `/health/live` | Процесс запущен |
| GET | `/health/ready` | Backend может подключиться к БД |
| GET | `/` | Метаданные сервиса |

## Аутентификация

| Метод | Путь | Доступ |
|---|---|---|
| POST | `/auth/login` | Публичный |
| GET | `/auth/me` | Bearer |

`POST /auth/login` принимает `{ "email": "...", "password": "..." }` и возвращает `{ "access_token": "...", "token_type": "bearer" }`.

## Пользователи и группы

Маршруты `/users` и `/groups` доступны администратору. Создание пользователя допускает роли `student`, `teacher`, `tutor`, `admin`; `group_id` может быть задан только студенту.

Подробные схемы генерируются из Pydantic-моделей в OpenAPI и являются источником истины.
