# aef-ci-demo

Демонстрационный сервис системы «Alma Event Flow» (AEF) для практической работы № 4
по методологиям разработки ПО: конвейер CI/CD в Jenkins.

Сервис на FastAPI отдаёт проверку живости и реестр персональных данных AEF на выпуске 0.5.1
(только метаданные полей: ключ, название, аудитории, шифрование; никаких значений).

| Файл | Назначение |
|---|---|
| `app/` | сервис: `/health`, `/api/registry`, `/api/registry/{key}` |
| `tests/` | тесты pytest |
| `Dockerfile` | стадии `runtime` (сервис) и `test` (сервис + тесты) |
| `Jenkinsfile` | конвейер: сборка образа, тесты в контейнере, стейджинг, дымовые тесты, подтверждение, продакшн |
| `deploy` | `./deploy staging|production <тег>`: запуск контейнера и ожидание healthy |
| `smoke-tests` | `./smoke-tests <хост> <окружение>`: проверки развёрнутого сервиса |
| `ci/jenkins/` | локальный Jenkins с клиентом Docker и Mailpit для писем |

## Запуск стенда

```bash
docker compose -f ci/jenkins/docker-compose.yml up -d --build
```

Jenkins: http://localhost:8090, письма: http://localhost:8025.
Стейджинг: http://localhost:8081/health, продакшн: http://localhost:8082/health.
