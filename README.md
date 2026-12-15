# PracticePlatform

Монорепозиторий учебной платформы: FastAPI backend, PostgreSQL, Telegram-бот и frontend-shell.

## Быстрый старт

```powershell
Copy-Item .env.example .env
notepad .env
docker compose up -d --build
```

После запуска:

- frontend: <http://localhost:3000>
- backend/OpenAPI: <http://localhost:8000/docs>
- backend readiness: <http://localhost:8000/health/ready>

Все сервисы запускаются из корня через `docker-compose.yml`. Backend перед стартом применяет Alembic-миграции и заполняет справочник ролей. Локальные `.env`, базы и секреты не коммитятся.

## Структура

- `backend/` — FastAPI, SQLAlchemy, Alembic, JWT и тесты;
- `frontend/` — Nginx shell с проксированием `/api` в backend;
- `vopros_tutoru/` — Telegram-бот анонимных обращений;
- `docs/` — архитектура, API-контракт, Docker и правила разработки.

Полная инструкция: [docs/docker.md](docs/docker.md). Контракт API: [docs/api-contracts.md](docs/api-contracts.md).
