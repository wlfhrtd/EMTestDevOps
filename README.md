
---

# 🐳 Python + Nginx Docker Compose Project

## 📂 Структура проекта

```
.
├── backend
│   ├── app.py           # Python-приложение
│   └── Dockerfile       # образ Python-приложения
├── docker-compose.yml
└── reverse_proxy
    └── nginx.conf       # конфигурация Nginx реверс-прокси

```

---

## ▶️ Как запустить проект

В корне проекта выполните:

```
docker compose up --build
```

* `--build` — гарантирует пересборку Python-образа при изменениях.
* После выполнения команда создаст два контейнера: `backend_service` и `reverse_proxy_service`.

Чтобы остановить проект без удаления ресурсов:

```
docker compose stop
```

Чтобы остановить проект и удалить контейнеры и сети:

```
docker compose down
```

> ⚠️ Если добавить `-v` к `down`, будут удалены тома данных.

---

## 🔍 Как проверить результат

1. Откройте браузер или используйте `curl`:

```
curl http://localhost
```

2. Вы должны увидеть ответ от Python-приложения (`app.py`).
   Nginx автоматически перенаправляет HTTP-запросы на контейнер `backend_service`.

---

## 🧠 Как работает схема

```
[Browser/Client] --> [Nginx Reverse Proxy] --> [Python App]
```

1. **Клиент** делает HTTP-запрос на порт 80 (хост-машины).
2. **Nginx** принимает запрос и проксирует его на контейнер `backend_service` (порт 8080).
3. **Python-приложение** обрабатывает запрос и возвращает ответ.
4. **Nginx** отправляет ответ обратно клиенту.

> Внутри Docker Compose для сетевого взаимодействия `reverse_proxy_service` и `backend_service` используют **имена сервисов как хосты** (`backend:8080`).

---
