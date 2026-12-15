# Evidence sheet — API Security Review

Target: apihunter lab at `http://127.0.0.1:8001` (deliberately vulnerable).
Full raw log: [`raw/evidence.txt`](raw/evidence.txt). Full report: [`sample-report.md`](sample-report.md).

## Confirmed 1 — admin endpoint without authentication

```
$ curl -i http://127.0.0.1:8001/api/admin
HTTP/1.0 200 OK
...
{"admin": true, "users": ["alice","bob"]}
```

No `Authorization` header was sent. This is a fact, not a heuristic.

## Confirmed 2 — another user's record

```
$ curl -i http://127.0.0.1:8001/api/users/2
HTTP/1.0 200 OK
...
{"id": 2, "name": "bob", "email": "bob@lab.local", "role": "admin", "extra": "sensitive"}
```

## Confirmed 3 — debug traceback

```
$ curl -i http://127.0.0.1:8001/api/debug
HTTP/1.0 200 OK
...
Traceback (most recent call last):
  File "/var/www/lab/app.py", line 42, in do_GET
Internal debug mode enabled
```

## Confirmed 4 — CORS wildcard with credentials

```
Access-Control-Allow-Origin: *
Access-Control-Allow-Credentials: true
Vary: (absent)
```

## Signal, not proof 1 — SQL error

```
$ curl -i "http://127.0.0.1:8001/api/search?q=%27"
HTTP/1.0 500 Internal Server Error
...
SQLSTATE[42000]: Syntax error or access violation: 1064 SQL syntax error near '''
```

In this lab the message is static (source review). On a real target this needs error-, boolean- and time-based confirmation before it is called SQL injection.

## Signal, not proof 2 — BOLA

`/api/users/1` and `/api/users/2` both returned 200 in one anonymous context. That is an authentication bypass, not proof of BOLA. BOLA needs two authenticated users: request user B's object with user A's token.

## Numbers

15 raw scanner findings → 8 issues → 4 confirmed, 2 need context, 1 informational, 1 not applicable.
