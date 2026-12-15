# API Security Assessment — Sample Report

**Target:** ApiHunter Lab API, `http://127.0.0.1:8001`
**Date:** 2026-12-15
**Tester:** bess1lie
**Tooling:** apihunter-bess1lie 1.2.1 (discover / scan / report), curl for manual verification, source review of the lab
**Scope:** only the local lab at `127.0.0.1:8001`
**Authorization:** local demo lab owned by the tester, source code available. No third-party systems were tested.
**Disclaimer:** this is a demonstration report against a synthetic target, not a client engagement. All data in the lab is fictional.

---

## 1. Executive summary

The external scan produced 15 raw findings. After manual verification and grouping, 8 issues remain: 4 confirmed, 2 that need more context, 1 informational, 1 not applicable to production.

The most serious one: the API does not require authentication where OpenAPI declares it. An anonymous request receives admin data and another user's record. This is not a heuristic, it was reproduced with curl.

Next in importance: the debug endpoint returns a stack trace and states that debug mode is enabled. After that come the incorrect CORS configuration, missing security headers and server version disclosure.

Two scanner findings (BOLA and SQL injection) are **not confirmed**. As they stand, they do not prove a vulnerability, but they indicate what to check next. That is a normal outcome: the scanner produces a list of hypotheses, a human writes the report.

---

## 2. Scope and methodology

One local API application was tested. The work used:

- passive analysis of the OpenAPI spec;
- active safe probes from apihunter in the `balanced` profile;
- manual reproduction of every finding with curl;
- comparison against the lab source code to separate the real cause from a simulated error;
- mapping to OWASP API Security Top 10 and WSTG.

Limitations: no DoS, no brute force, no real accounts, no attempts to extract data beyond one demo record.

---

## 3. Findings summary

| ID | Finding | Scanner severity | Status | Final severity |
|---|---|---|---|---|
| F-01 | No authentication on `/api/admin`, `/api/users/{id}`, `/api/protected` | High | Confirmed | **High** |
| F-02 | CORS: `ACAO: *` + `ACAC: true` | High | Confirmed | **Medium** |
| F-03 | Debug endpoint returns a stack trace | Medium | Confirmed | **Medium** |
| F-04 | Possible BOLA/IDOR on `/api/users/{id}` | Medium | Needs context | **Not confirmed** |
| F-05 | Possible SQL injection (`q='` → 500 + SQL fragment) | Medium | Needs context | **Not confirmed** |
| F-06 | No rate limiting on `/api/login` | Low | Partial | **Low / Info** |
| F-07 | Missing `X-Content-Type-Options`, `X-Frame-Options`; duplicate `Server` | Low | Confirmed | **Low** |
| F-08 | `http://` server URL in the spec | Medium | Not applicable | **N/A (lab)** |

---

## 4. Details

### F-01. Missing authentication and authorization on API endpoints

**Severity:** High · **OWASP API:** API1/API5 · **Status:** confirmed

The spec declares `bearerAuth`, but the runtime does not check the token.

Evidence:

```
GET /api/admin            → 200 {"admin": true, "users": ["alice","bob"]}
GET /api/users/2          → 200 {"id":2,"name":"bob","email":"bob@lab.local","role":"admin","extra":"sensitive"}
GET /api/protected        → 200 {"protected":true,"data":"lab-test"}
```

None of the requests carried an `Authorization` header.

**Impact.** Anyone who can reach the service reads admin data and other users' records. In a real application this is a user-data leak, a role bypass and a fast path to full compromise.

**Recommendation.** A central auth middleware with default-deny. Check not only authentication but object-level authorization (every request is compared against the resource owner). Add tests: anonymous → 401, user A requesting object B → 403, admin → 200.

---

### F-02. CORS: wildcard origin together with credentials

**Severity:** Medium (scanner: High) · **OWASP API:** API8 · **Status:** confirmed

```
Access-Control-Allow-Origin: *
Access-Control-Allow-Credentials: true
Vary: (absent)
```

**Why Medium, not High.** The server does not reflect an arbitrary `Origin`; it always returns `*`. Modern browsers do not send cookies with `ACAO: *`, so a cross-origin response with someone else's cookie cannot be read directly. This is an incorrect and dangerous configuration: it is invalid per the spec and becomes critical the moment someone replaces `*` with origin reflection. `Vary: Origin` is also missing, so a cache can serve someone else's response.

**Recommendation.** An exact origin allowlist, `Vary: Origin`, and remove `Allow-Credentials` if it is not needed.

---

### F-03. Debug endpoint exposes internal information

**Severity:** Medium · **OWASP API:** API8 · **Status:** confirmed

```
GET /api/debug → 200
Traceback (most recent call last):
  File "/var/www/lab/app.py", line 42, in do_GET
Internal debug mode enabled
```

**Impact.** A file path, a code fragment and confirmation of debug mode. In real applications such responses often carry environment variables, SQL queries and request contents.

**Recommendation.** Remove the endpoint from production, disable debug, return generic errors with a request id for support.

---

### F-04. Possible BOLA/IDOR — not confirmed

**Scanner severity:** Medium · **Status:** needs context

The scanner sees that `id=1` and `id=2` both return 200 with different bodies. But the requests came from a single anonymous context. BOLA is proven differently: two different authenticated users, then user B's object requested with user A's token. Here there is no authentication at all, so this finding is absorbed by F-01. As a separate BOLA it is not confirmed.

**Next step.** After authentication is fixed: create users A and B, take their tokens, request object B with token A. Expected 403; anything else is BOLA.

---

### F-05. Possible SQL injection — not confirmed

**Scanner severity:** Medium · **Status:** needs context

```
GET /api/search?q=%27 → 500
SQLSTATE[42000]: Syntax error or access violation: 1064 SQL syntax error near '''
```

A response to a quote is a signal that input reaches the SQL parser, or simulates that. But there is no proof that a query executed: in this lab the message is static (visible in the source). On a real target you test error-based, boolean- and time-based payloads, and you extract data minimally and only after permission.

**Recommendation.** Parameterized queries, input validation, generic errors.

---

### F-06. No rate limiting on `/api/login`

**Severity:** Low / Info · **Status:** partial

Five consecutive requests returned 200, no 429. Five requests are too few to prove the absence of a limit. You need 50–100 attempts and a lockout/backoff check, and only on a test stand.

**Recommendation.** Limits per IP and per account, delay, MFA for sensitive accounts, anomaly alerts.

---

### F-07. Security headers and server version disclosure

**Severity:** Low · **Status:** confirmed

`X-Content-Type-Options: nosniff`, `X-Frame-Options` / `frame-ancestors` and CSP are missing. The `Server` header is duplicated:

```
Server: BaseHTTP/0.6 Python/3.14.10
Server: lab-nginx/1.18
```

The Python and framework versions are disclosed. For an attacker this saves fingerprinting time.

**Recommendation.** Keep a single neutral `Server`, add the headers, enable HSTS after moving to HTTPS.

---

### F-08. Cleartext HTTP in the server URL

**Severity:** N/A · **Status:** not applicable

The spec points to `http://127.0.0.1:8001`. For a local lab this is expected. The tool itself marks such findings as lab-only. In production: HTTPS, HSTS, redirect from HTTP.

---

## 5. Prioritized remediation plan

1. Auth + object-level authorization (F-01) — immediately.
2. Remove the debug endpoint (F-03) — immediately.
3. CORS allowlist (F-02) — this sprint.
4. Security headers and `Server` (F-07) — quick fixes.
5. Rate limiting (F-06) — quick fixes.
6. Parameterized queries and generic errors (F-05) — before release.
7. BOLA retest (F-04) after authorization is fixed.

---

## 6. What was not tested

Business logic, multi-tenancy with real tokens, file upload, SSRF, XXE, deserialization, races, DoS, WebSocket, the mobile client, infrastructure, dependency CVEs, social engineering.

---

## 7. Retest

After the fixes: re-run apihunter, new run ID, compare against this report. A finding is closed only with evidence: request and response.

---

## Appendix

- Raw tool report: `raw/report.md`, `raw/report.html`, `raw/report.sarif`
- Manual verification evidence: `raw/evidence.txt`
- Environment: local apihunter lab, Python 3.14.10, date 2026-12-15
