## Структура проекта

main
│
├── backend/
│   ├── app/
│   │   ├── api/                 # Общие маршруты API
│   │   ├── core/                # Настройки, конфигурация
│   │   ├── database/            # Подключение к БД
│   │   ├── models/              # Общие модели БД
│   │   ├── schemas/             # Общие Pydantic-схемы
│   │   ├── modules/
│   │   │   ├── attendance/     # Посещаемость
│   │   │   ├── grades/          # Успеваемость
│   │   │   ├── documents/       # Генерация документов
│   │   │   ├── workload/        # Генератор нагрузки
│   │   │   ├── comments/        # Комментарии педагогов
│   │   │   └── knowledge/       # База инструкций
│   │   └── main.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── app/                 # Запуск приложения, маршруты
│   │   ├── components/          # Общие компоненты
│   │   ├── features/
│   │   │   ├── attendance/
│   │   │   ├── grades/
│   │   │   ├── documents/
│   │   │   ├── workload/
│   │   │   ├── comments/
│   │   │   └── knowledge/
│   │   ├── services/            # Запросы к API
│   │   └── types/               # Общие типы TypeScript
│   ├── package.json
│   └── Dockerfile
│
├── bot/
│   └── anonymous-feedback/      # Бот анонимных обращений
│
├── docs/
│   ├── requirements.md          # Требования заказчика
│   ├── architecture.md           # Архитектура проекта
│   ├── api-contracts.md          # Согласованные API
│   ├── database.md               # Структура БД
│   ├── task-distribution.md      # Распределение задач
│   └── meeting-notes/             # Итоги встреч (папка для PM)
│
├── .gitignore
├── .env.example
├── README.md
└── docker-compose.yml


## Задачи и уровень их выполнения будут находиться в GitHub Issues и GitHub Projects

Ссылка: https://github.com/users/varvarazozulenko/projects/1/views/1