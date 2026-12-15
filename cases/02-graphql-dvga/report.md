# gqlhunter — GraphQL Schema Report

> **Disclaimer:** All findings below are **heuristic** — based on field/argument names.
> "Potential" means manual verification is required, *not* confirmed vulnerability.
> This tool performs detection-only analysis; mutations are never executed automatically.

**Target:** http://127.0.0.1:5013/graphql
**Scan Run ID:** 1
**Date:** 2026-12-15 17:22:10

---

## Discovered Endpoints


- **http://127.0.0.1:5013/graphql** — status: `enabled`


---

## Schema Overview


- **Query Type:** `Query`
- **Mutation Type:** `Mutation`
- **Subscription Type:** `—`
- **Total Types:** 21

### Queries (12)

| Field | Return Type | Args |
|-------|-------------|------|
| `audits` | `—` | — |
| `deleteAllPastes` | `Boolean` | — |
| `me` | `UserObject` | [, {, ", n, a, m, e, ", :,  , ", t, o, k, e, n, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `paste` | `PasteObject` | [, {, ", n, a, m, e, ", :,  , ", i, d, ", ,,  , ", t, y, p, e, ", :,  , ", I, n, t, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", t, i, t, l, e, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `pastes` | `—` | [, {, ", n, a, m, e, ", :,  , ", p, u, b, l, i, c, ", ,,  , ", t, y, p, e, ", :,  , ", B, o, o, l, e, a, n, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", l, i, m, i, t, ", ,,  , ", t, y, p, e, ", :,  , ", I, n, t, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", f, i, l, t, e, r, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `readAndBurn` | `PasteObject` | [, {, ", n, a, m, e, ", :,  , ", i, d, ", ,,  , ", t, y, p, e, ", :,  , ", I, n, t, ", }, ] |
| `search` | `—` | [, {, ", n, a, m, e, ", :,  , ", k, e, y, w, o, r, d, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `systemDebug` | `String` | [, {, ", n, a, m, e, ", :,  , ", a, r, g, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `systemDiagnostics` | `String` | [, {, ", n, a, m, e, ", :,  , ", u, s, e, r, n, a, m, e, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", p, a, s, s, w, o, r, d, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", c, m, d, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `systemHealth` | `String` | — |
| `systemUpdate` | `String` | — |
| `users` | `—` | [, {, ", n, a, m, e, ", :,  , ", i, d, ", ,,  , ", t, y, p, e, ", :,  , ", I, n, t, ", }, ] |



### Mutations (7)

| Field | Return Type | Args |
|-------|-------------|------|
| `createPaste` | `CreatePaste` | [, {, ", n, a, m, e, ", :,  , ", b, u, r, n, ", ,,  , ", t, y, p, e, ", :,  , ", B, o, o, l, e, a, n, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", c, o, n, t, e, n, t, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", p, u, b, l, i, c, ", ,,  , ", t, y, p, e, ", :,  , ", B, o, o, l, e, a, n, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", t, i, t, l, e, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `createUser` | `CreateUser` | [, {, ", n, a, m, e, ", :,  , ", u, s, e, r, D, a, t, a, ", ,,  , ", t, y, p, e, ", :,  , ", N, O, N, _, N, U, L, L, ", }, ] |
| `deletePaste` | `DeletePaste` | [, {, ", n, a, m, e, ", :,  , ", i, d, ", ,,  , ", t, y, p, e, ", :,  , ", I, n, t, ", }, ] |
| `editPaste` | `EditPaste` | [, {, ", n, a, m, e, ", :,  , ", c, o, n, t, e, n, t, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", i, d, ", ,,  , ", t, y, p, e, ", :,  , ", I, n, t, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", t, i, t, l, e, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `importPaste` | `ImportPaste` | [, {, ", n, a, m, e, ", :,  , ", h, o, s, t, ", ,,  , ", t, y, p, e, ", :,  , ", N, O, N, _, N, U, L, L, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", p, a, t, h, ", ,,  , ", t, y, p, e, ", :,  , ", N, O, N, _, N, U, L, L, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", p, o, r, t, ", ,,  , ", t, y, p, e, ", :,  , ", I, n, t, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", s, c, h, e, m, e, ", ,,  , ", t, y, p, e, ", :,  , ", N, O, N, _, N, U, L, L, ", }, ] |
| `login` | `Login` | [, {, ", n, a, m, e, ", :,  , ", p, a, s, s, w, o, r, d, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", u, s, e, r, n, a, m, e, ", ,,  , ", t, y, p, e, ", :,  , ", S, t, r, i, n, g, ", }, ] |
| `uploadPaste` | `UploadPaste` | [, {, ", n, a, m, e, ", :,  , ", c, o, n, t, e, n, t, ", ,,  , ", t, y, p, e, ", :,  , ", N, O, N, _, N, U, L, L, ", }, ,,  , {, ", n, a, m, e, ", :,  , ", f, i, l, e, n, a, m, e, ", ,,  , ", t, y, p, e, ", :,  , ", N, O, N, _, N, U, L, L, ", }, ] |




---

## Risk Findings


| Severity | Category | Detail |
|----------|----------|--------|
| **medium** | field_name_heuristic | None |
| **medium** | field_name_heuristic | None |
| **critical** | field_name_heuristic | IDOR candidate args: id |
| **medium** | field_name_heuristic | IDOR candidate args: id |
| **info** | field_name_heuristic | None |
| **info** | field_name_heuristic | None |
| **medium** | field_name_heuristic | None |
| **critical** | field_name_heuristic | None |



---

## Auth Analysis


*No auth analysis results. Run `gqlhunter auth` first.*


---

*Report generated by [gqlhunter](https://github.com/bess1lie/gqlhunter) v0.3.0*