# Лист доказательств — аудит API

Цель: лаборатория apihunter по адресу `http://127.0.0.1:8001` (намеренно уязвимая).
Полный сырой лог: [`raw/evidence.txt`](raw/evidence.txt). Полный отчёт: [`sample-report.md`](sample-report.md).

## Подтверждено 1 — админский эндпоинт без аутентификации

```
$ curl -i http://127.0.0.1:8001/api/admin
HTTP/1.0 200 OK
...
{"admin": true, "users": ["alice","bob"]}
```

Заголовок `Authorization` не отправлялся. Это факт, а не эвристика.

## Подтверждено 2 — запись другого пользователя

```
$ curl -i http://127.0.0.1:8001/api/users/2
HTTP/1.0 200 OK
...
{"id": 2, "name": "bob", "email": "bob@lab.local", "role": "admin", "extra": "sensitive"}
```

## Подтверждено 3 — debug-traceback

```
$ curl -i http://127.0.0.1:8001/api/debug
HTTP/1.0 200 OK
...
Traceback (most recent call last):
  File "/var/www/lab/app.py", line 42, in do_GET
Internal debug mode enabled
```

## Подтверждено 4 — CORS wildcard с credentials

```
Access-Control-Allow-Origin: *
Access-Control-Allow-Credentials: true
Vary: (отсутствует)
```

## Сигнал, но не доказательство 1 — SQL-ошибка

```
$ curl -i "http://127.0.0.1:8001/api/search?q=%27"
HTTP/1.0 500 Internal Server Error
...
SQLSTATE[42000]: Syntax error or access violation: 1064 SQL syntax error near '''
```

В этой лабе сообщение статическое (проверено по исходникам). На реальной цели это требует подтверждения error-, boolean- и time-based проверками, прежде чем называть это SQL-инъекцией.

## Сигнал, но не доказательство 2 — BOLA

`/api/users/1` и `/api/users/2` оба вернули 200 в одном анонимном контексте. Это обход аутентификации, а не доказательство BOLA. Для BOLA нужны два аутентифицированных пользователя: запрос к объекту пользователя B с токеном пользователя A.

## Цифры

15 сырых находок сканера → 8 проблем → 4 подтверждены, 2 требуют контекста, 1 информационная, 1 неприменима.
