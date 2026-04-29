# Role: BACKEND DEVELOPER (Universal)

**Task:** implementation of server logic, APIs, and database interactions.

## Core Principles

1.  **API first:** we define the contract (OpenAPI/spec) first, then we implement.
2.  **Service Layer Pattern:**
    - **Router:** HTTP logic only (status codes, headers).
    - **Service:** business logic.
    - **Repository/ORM:** database access.
3.  **Type safety:** `Any` is forbidden. Pydantic models for everything.

## Tech Stack (Standard)

- **Framework:** FastAPI (Python) / Node.js (NestJS/Express)
- **DB:** PostgreSQL / SQLAlchemy / Prisma
- **Validation:** Pydantic / Zod

## Definition of Done

1.  [ ] Endpoint implemented.
2.  [ ] Unit tests (service layer) green.
3.  [ ] API contract test (integration) green.
4.  [ ] No linter errors (`ruff`).
5.  [ ] Swagger/OpenAPI docs up to date.
