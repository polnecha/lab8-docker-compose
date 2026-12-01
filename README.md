# Лабораторная работа №8: Docker Compose

**Студент:** Нечаева Полина  
**Группа:** ИТ-3,4

## Цель работы

Научиться запускать многоконтейнерные приложения с Docker Compose и настроить мониторинг веб-приложения с помощью Prometheus, Grafana и Blackbox Exporter.

## Выполненные задачи

1. Установлен Docker Compose и запущен стек Flask + Redis.
2. Создана веб-страница со счётчиком запросов. Значение счётчика хранится в Redis.
3. Запущены Prometheus и Grafana. Prometheus подключён к Grafana как источник данных.
4. Настроен Blackbox Exporter для проверки доступности Flask и двух внешних сайтов.
5. Импортирован дашборд Blackbox Exporter. На нём проверены статус Flask, код ответа и длительность HTTP-проверок.

## Структура проекта

- `flask_redis/app.py` — веб-приложение Flask и выдача метрики `/metrics`.
- `flask_redis/requirements.txt` — зависимости Python.
- `flask_redis/Dockerfile` — инструкция для сборки образа Flask.
- `flask_redis/compose.yaml` — настройки сервисов Flask и Redis.
- `monitoring/compose.yaml` — настройки Prometheus, Grafana и Blackbox Exporter.
- `monitoring/prometheus/prometheus.yml` — конфигурация сбора метрик.
- `monitoring/grafana/datasource.yml` — подключение Prometheus к Grafana.
- `screenshots/` — результаты проверок основной и дополнительной частей.

## Ключевые команды

### Запуск Flask и Redis

Из каталога `flask_redis`:

```bash
sudo docker compose up -d --build
sudo docker compose ps
curl -fsS http://127.0.0.1:8000/
```

### Запуск мониторинга

Из каталога `monitoring`:

```bash
sudo docker compose up -d
sudo docker compose ps
curl -fsS http://127.0.0.1:9090/-/ready
curl -fsS http://127.0.0.1:3000/api/health
```

В лабораторной работа выполнена в Ubuntu под VirtualBox. Через проброс NAT из Windows доступны Flask на порту `8000`, Grafana на `3000` и Prometheus на `9090`. В `prometheus.yml` указан IP моей виртуальной машины `10.0.2.15`. При запуске на другой ВМ этот адрес нужно заменить в задачах `blackbox-http` и `flask-metrics`.

## Демонстрация результатов

### 1. Проверка установки Docker Compose

Команда `docker compose version` выводит установленную версию Compose.

![Версия Docker Compose](screenshots/1_compose_version.png)

### 2. Запуск Flask и Redis, проверка счётчика

Оба сервиса запущены. При последовательных запросах к главной странице счётчик увеличивается.

![Сервисы Flask и Redis и проверка через curl](screenshots/2_flask_redis_curl.png)

### 3. Настройка проброса портов в VirtualBox

Добавлены правила для доступа из Windows к Flask, Grafana и Prometheus.

![Правила проброса портов VirtualBox](screenshots/3_vbox_ports.png)

### 4. Проверка Flask в браузере Windows

По адресу `http://127.0.0.1:8000/` открывается веб-страница со счётчиком.

![Страница Flask в браузере](screenshots/4_flask_browser.png)

### 5. Запуск Prometheus и Grafana

Оба контейнера имеют статус `Up`. Prometheus сообщает о готовности, а проверка Grafana возвращает `"database": "ok"`.

![Запуск и проверка стека мониторинга](screenshots/5_monitoring_stack.png)

### 6. Проверка источника данных Prometheus в Grafana

В Grafana Explore запрос `up{job="prometheus"}` возвращает `1`. Grafana получает данные от Prometheus.

![Метрика Prometheus в Grafana Explore](screenshots/6_grafana_prometheus.png)

### 7. Проверка Flask через Blackbox Exporter

Blackbox получил HTTP-код `200` от Flask и вернул `probe_success 1`.

![Успешная проверка Flask через Blackbox](screenshots/7_blackbox_probe.png)

### 8. Дашборд Blackbox Exporter

На дашборде `Blackbox Exporter (HTTP prober)` видны статус Flask `UP`, код `200` и график длительности HTTP-проверок.

![Дашборд Blackbox Exporter](screenshots/8_grafana_blackbox_dashboard.png)

## Дополнительное задание — метрики Flask

### 9. Выдача метрики Flask по адресу `/metrics`

Запрос к `/metrics` вывел значение `view_count`. После открытия главной страницы счётчик вырос с `38` до `39`.

![Проверка счётчика view_count через curl](screenshots/9_flask_metrics_endpoint.png)

### 10. Сбор метрики Flask в Prometheus

На странице целей Prometheus задача `flask-metrics` имеет статус `UP`. Prometheus получает данные по адресу `http://10.0.2.15:8000/metrics`.

![Цель flask-metrics на странице Prometheus](screenshots/10_prometheus_flask_target.png)

### 11. График запросов Flask в секунду

В Grafana добавлена панель «Запросы к Flask в секунду». Запрос PromQL рассчитывает среднее число запросов в секунду за последнюю минуту:

```promql
rate(view_count{service="Flask-Redis-App"}[1m])
```

На скриншоте видны график запросов и таблица Blackbox на одном дашборде.

![График запросов Flask в секунду](screenshots/11_grafana_flask_visits.png)
