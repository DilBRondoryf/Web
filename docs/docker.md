# Запуск в Docker

Сейчас в Docker готов к запуску Telegram-бот. Backend и frontend пока не содержат исходного кода и в Compose не подключены.

1. Создать корневой файл с настройками:

   ```powershell
   Copy-Item .env.example .env
   ```

   Старый вариант `vopros_tutoru/.env` также поддерживается. Если существуют оба файла, значения из корневого `.env` имеют приоритет.

   Для production можно взять шаблон с более строгим уровнем логирования:

   ```powershell
   Copy-Item .env.production.example .env
   ```

2. Заполнить `BOT_TOKEN` и `ADMIN_ID`. Остальные параметры:

   - `APP_ENV` — окружение (`development` или `production`);
   - `LOG_LEVEL` — `CRITICAL`, `ERROR`, `WARNING`, `INFO` или `DEBUG`;
   - `DB_FILE` — путь к SQLite при локальном запуске. В Compose он принудительно заменяется на `/data/bot_data.db`.

3. Запустить Docker Desktop, затем из корня проекта выполнить:

   ```powershell
   docker compose up -d --build bot
   docker compose logs -f bot
   ```

SQLite-файл хранится в именованном volume `web_bot_data` и не пропадает при пересоздании контейнера.

Контейнер запускается от непривилегированного пользователя, с read-only файловой системой и отдельным writable volume только для базы данных.

Остановить контейнер:

```powershell
docker compose down
```
