# Docker и запуск

Проект запускается из корня одним Compose-файлом. Сервисы подключены к общей сети:

```text
PostgreSQL ──> backend ──> frontend (/api)
                    └────> bot (общая сеть, BACKEND_URL)
```

## Первый запуск

```powershell
Copy-Item .env.example .env
notepad .env
docker compose config
docker compose up -d --build
docker compose ps
```

Заполнить в `.env` обязательно нужно `POSTGRES_PASSWORD`, `SECRET_KEY`, `BOT_TOKEN` и `ADMIN_ID`.
Значения `DATABASE_URL` в Compose собирается из параметров PostgreSQL, поэтому пароль должен совпадать с `POSTGRES_PASSWORD`.

Проверки:

```powershell
curl http://localhost:8000/health/live
curl http://localhost:8000/health/ready
curl http://localhost:3000/health/live
```

Документация API: <http://localhost:8000/docs>. Через frontend API доступен по `http://localhost:3000/api/v1`.

## Логи и остановка

```powershell
docker compose logs -f backend
docker compose logs -f bot
docker compose logs -f db
docker compose down
```

`docker compose down` сохраняет данные в volumes. Для полного удаления данных используется отдельная команда:

```powershell
docker compose down -v
```

## Миграции и резервная копия

Миграции применяются автоматически при старте backend (`alembic upgrade head`), затем добавляются начальные роли.

```powershell
docker compose exec backend alembic current
docker compose exec db pg_dump -U practice -d practice > backup.sql
Get-Content backup.sql | docker compose exec -T db psql -U practice -d practice
```

Перед production-деплоем сменить все placeholder-значения и ограничить `CORS_ORIGINS` реальным доменом.
