# Security Findings Report

## Summary
- **Critical/High**: 6
- **Medium**: 5
- **Low/Info**: 4

## Findings
### Endpoint accessible without authentication
- **Severity**: High
- **Confidence**: Medium
- **Check Type**: auth
- **Endpoint**: `GET /api/users/{id}`
- **Detail**: Endpoint /api/users/{id} (GET) returned 200 without credentials (spec says auth required) — possible auth bypass, verify manually.
- **Remediation**: Ensure endpoint enforces authentication and returns 401/403 for anonymous.

### Endpoint accessible without authentication
- **Severity**: High
- **Confidence**: Medium
- **Check Type**: auth
- **Endpoint**: `GET /api/admin`
- **Detail**: Endpoint /api/admin (GET) returned 200 without credentials (spec says auth required) — possible auth bypass, verify manually.
- **Remediation**: Ensure endpoint enforces authentication and returns 401/403 for anonymous.

### Endpoint accessible without authentication
- **Severity**: High
- **Confidence**: Medium
- **Check Type**: auth
- **Endpoint**: `GET /api/protected`
- **Detail**: Endpoint /api/protected (GET) returned 200 without credentials (spec says auth required) — possible auth bypass, verify manually.
- **Remediation**: Ensure endpoint enforces authentication and returns 401/403 for anonymous.

### CORS wildcard with credentials
- **Severity**: High
- **Confidence**: High
- **Check Type**: cors
- **Endpoint**: `GET /api/users/{id}`
- **Detail**: Endpoint /api/users/{id} sends ACAO: * and ACAC: true.
- **Remediation**: Do not use wildcard with credentials.

### CORS wildcard with credentials
- **Severity**: High
- **Confidence**: High
- **Check Type**: cors
- **Endpoint**: `GET /api/admin`
- **Detail**: Endpoint /api/admin sends ACAO: * and ACAC: true.
- **Remediation**: Do not use wildcard with credentials.

### CORS wildcard with credentials
- **Severity**: High
- **Confidence**: High
- **Check Type**: cors
- **Endpoint**: `GET /api/debug`
- **Detail**: Endpoint /api/debug sends ACAO: * and ACAC: true.
- **Remediation**: Do not use wildcard with credentials.

### Insecure server URL (http)
- **Severity**: Medium
- **Confidence**: High
- **Check Type**: spec_security
- **Detail**: Server URL &#x27;http://127.0.0.1:8001&#x27; uses plain http — should be https with HSTS.
- **Remediation**: Use https:// and set Strict-Transport-Security.

### Potential debug/admin endpoint exposed
- **Severity**: Medium
- **Confidence**: Medium
- **Check Type**: info_leak
- **Endpoint**: `GET /api/admin`
- **Detail**: Endpoint /api/admin looks like a debug/admin path exposed in spec.
- **Remediation**: Remove debug endpoints from production spec or protect with auth.

### Potential debug/admin endpoint exposed
- **Severity**: Medium
- **Confidence**: Medium
- **Check Type**: info_leak
- **Endpoint**: `GET /api/debug`
- **Detail**: Endpoint /api/debug looks like a debug/admin path exposed in spec.
- **Remediation**: Remove debug endpoints from production spec or protect with auth.

### Possible BOLA/IDOR (heuristic)
- **Severity**: Medium
- **Confidence**: Low
- **Check Type**: idor
- **Endpoint**: `GET /api/users/{id}`
- **Detail**: Endpoint /api/users/{id} returned 200 for both id=1 (54B) and id=2 (89B) without ownership context — manual verification needed.
- **Remediation**: Verify authorization on object access; test with two users&#x27; tokens.

### Possible SQL error in response (heuristic)
- **Severity**: Medium
- **Confidence**: Low
- **Check Type**: injection
- **Endpoint**: `GET /api/users/{id}`
- **Detail**: Endpoint /api/users/{id} probe with &#x27; returned 500 with SQL fragment.
- **Remediation**: Use parameterized queries; sanitize inputs.

### No rate limiting observed (heuristic)
- **Severity**: Low
- **Confidence**: Low
- **Check Type**: rate_limit
- **Endpoint**: `GET /api/users/{id}`
- **Detail**: Endpoint /api/users/{id} allowed 5 rapid requests without 429.
- **Remediation**: Enable rate limiting (429 with Retry-After).

### Missing X-Content-Type-Options
- **Severity**: Low
- **Confidence**: Medium
- **Check Type**: headers
- **Endpoint**: `GET /api/users/{id}`
- **Detail**: Endpoint /api/users/{id} missing X-Content-Type-Options: nosniff.
- **Remediation**: Add X-Content-Type-Options: nosniff

### Missing X-Frame-Options / CSP frame-ancestors
- **Severity**: Low
- **Confidence**: Low
- **Check Type**: headers
- **Endpoint**: `GET /api/users/{id}`
- **Detail**: Endpoint /api/users/{id} missing clickjacking protection.
- **Remediation**: Add X-Frame-Options: DENY or CSP frame-ancestors

### Server header disclosure
- **Severity**: Low
- **Confidence**: High
- **Check Type**: headers
- **Endpoint**: `GET /api/users/{id}`
- **Detail**: Endpoint /api/users/{id} leaks Server: &#x27;BaseHTTP/0.6 Python/3.14.10, lab-nginx/1.18&#x27; X-Powered-By: &#x27;&#x27;
- **Remediation**: Remove or obscure Server / X-Powered-By headers.
