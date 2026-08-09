# Changelog

## [0.1.0] - 2026-08-09

### 🚀 Что сделано

#### Бэкенд
- Создана структура папок `backend/`
- Установлен FastAPI
- Запущен базовый сервер на порту 8000
- Сделаны эндпоинты:
  - `GET /` - информация о сервисе
  - `GET /health` - проверка статуса

#### Фронтенд
- Создана структура папок `frontend/`
- Установлен React + Vite + TypeScript
- Запущен dev-сервер на порту 5173
- Установлен Ant Design для UI

#### Docker
- Создан `Dockerfile` для бэкенда
- Создан `Dockerfile` для фронтенда
- Создан `docker-compose.yml` для запуска всех сервисов

### 📦 Как запустить

```bash
# Через Docker
docker-compose up -d

# Или локально:
# Бэкенд
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

# Фронтенд
cd frontend
npm install
npm run dev