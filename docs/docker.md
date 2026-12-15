# Запуск в Docker

Сейчас в Docker готов к запуску Telegram-бот. Backend и frontend пока не содержат исходного кода и в Compose не подключены.

1. Если файла с настройками ещё нет, создать его:

   ```powershell
   Copy-Item vopros_tutoru/.env.example vopros_tutoru/.env
   ```

2. Заполнить `BOT_TOKEN` и `ADMIN_ID` в `vopros_tutoru/.env`.

3. Запустить Docker Desktop, затем из корня проекта выполнить:

   ```powershell
   docker compose up -d --build bot
   docker compose logs -f bot
   ```

SQLite-файл хранится в именованном volume `web_bot_data` и не пропадает при пересоздании контейнера.

Остановить контейнер:

```powershell
docker compose down
```
