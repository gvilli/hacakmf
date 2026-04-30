# ADR-001: Data Fetching Strategy — Strangler Pattern with TanStack Query

**Date:** 2026-04-30
**Status:** Accepted
**Deciders:** 02_FRONTEND (agent)

---

## Context

The Phase 2 frontend is a prototype with no live backend. Phase 3 will wire real API
endpoints from `specs/openapi.yaml`. The prototype must:
1. Render data immediately without a backend.
2. Allow Phase 3 to connect the real API with **zero changes to components or hooks**.

## Decision

Use a **strangler pattern** at the API adapter layer:

```
Page (thin wrapper)
  └── useOffers() / useUpdateOffer()   ← TanStack Query hooks
        └── fetchOffers() / updateOffer()   ← src/lib/api/offers.ts
              └── mockOffers[]              ← src/lib/mock-data/offers.ts
```

`src/lib/api/offers.ts` is the **only file that changes** when the backend is ready.
Replace the mock implementations with real `fetch()` calls to `NEXT_PUBLIC_API_URL`.

## Consequences

**Good:**
- Components and hooks are backend-agnostic from day one.
- Phase 3 handoff is a one-file change, not a refactor.
- TanStack Query gives loading/error/stale states for free.
- `queryClient.invalidateQueries` after mutations keeps the list in sync without
  manual state management.

**Trade-offs:**
- Slight indirection (mock → hook → component) instead of inline `useEffect`.
- `mockOffers` is an in-memory array; POST mutations update the array in the response
  but not the source array (Phase 3 will fix this via real API responses).

## Alternatives Rejected

| Alternative | Reason rejected |
|---|---|
| `useEffect` + `fetch()` in page component | Tightly couples fetching to component; cannot replace with real API cleanly |
| SWR | Project already chose TanStack Query (wider ecosystem, better mutation support) |
| Server Components with `fetch()` | Require real backend; breaks prototype; incompatible with `"use client"` drawer |

## Phase 3 Migration Checklist

- [ ] Replace `fetchOffers()` body in `src/lib/api/offers.ts` with real `fetch()`
- [ ] Replace `updateOffer()` body with real `PATCH /offers/{offerId}`
- [ ] Remove `src/lib/mock-data/offers.ts`
- [ ] Remove `delay()` helper from `src/lib/api/offers.ts`
- [ ] Set `NEXT_PUBLIC_API_URL` in `.env.local`
