# Evidence sheet — GraphQL Review

Target: Damn Vulnerable GraphQL Application (DVGA), local instance at `http://127.0.0.1:5013/graphql`.
DVGA is deliberately vulnerable. This sheet shows how findings are verified, not that a production system was attacked.

## 1. Introspection is enabled

Request:

```graphql
{ __schema { queryType { name } mutationType { name } } }
```

Response:

```json
{"data":{"__schema":{"queryType":{"name":"Query"},"mutationType":{"name":"Mutations"}}}}
```

Why it matters: the whole schema is readable without authentication. Field names, arguments and mutations come for free.

## 2. Unauthenticated user listing — confirmed

Request:

```graphql
{ users { username } }
```

Response:

```json
{"data":{"users":[{"username":"admin"},{"username":"operator"}]}}
```

No `Authorization` header was sent. This is an access-control issue, not a heuristic.

## 3. Public paste metadata

`{ pastes(public: true) { id title } }` returned 10 pastes without authentication. Whether this is a problem depends on the product: public pastes may be intended. Treated as informational until ownership rules are checked.

## 4. gqlhunter heuristic findings — 8, none confirmed

The tool reported 8 risk findings: 2 critical IDOR candidates on `id` arguments, 4 medium and 2 info. These are name-based heuristics around `paste(id:)`, `deletePaste(id:)` and similar. They are leads. To confirm IDOR you need two users and two tokens, then request B's object with A's token.

## 5. Numbers that do not match at first glance

- gqlhunter: 21 types. Live introspection: 29. The difference is 8 `__` introspection types (`__Schema`, `__Type`, `__Field`, `__InputValue`, `__EnumValue`, `__Directive`, `__TypeKind`, `__DirectiveLocation`). Both numbers are correct for different questions.
- gqlhunter report says mutation type `Mutation`; the live schema says `Mutations`. Worth checking in the tool's schema parser.

## What this case proves

- I can run GraphQL discovery and a risk pass.
- I verify leads manually instead of copying the scanner.
- I separate "confirmed" from "heuristic" and say which is which.
