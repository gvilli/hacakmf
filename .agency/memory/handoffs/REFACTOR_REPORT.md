# REFACTOR_REPORT.md

**Role:** 02_FRONTEND
**Date:** 2026-04-30
**Source:** `.agency/inbox/02_frontend/_ui_export/`
**Target:** `frontend/` (Next.js app with `src/` layout)

---

## Summary

The inbox v0 export was a monolithic Next.js prototype with:
- 217-LOC `page.tsx` (inline demo data + useEffect simulation)
- Mock API calls (`setTimeout`) scattered inside components
- Wrong type enums (`OFFICINA`, `CARPENTERIA`, `OffersListResponse`)
- i18n keys returning themselves as values

The refactored `frontend/` is a clean layered app that builds and type-checks with zero errors.

---

## What Changed

### 1. Directory Structure

```
frontend/
├── src/
│   ├── app/                  # Next.js App Router
│   │   ├── layout.tsx        # Root layout
│   │   └── (app)/
│   │       ├── layout.tsx    # App shell + QueryProvider
│   │       └── offers/page.tsx   # Thin wrapper (30 LOC)
│   ├── lib/
│   │   ├── types/offer.ts    # Types from openapi.yaml
│   │   ├── i18n/
│   │   │   ├── index.ts      # t() function
│   │   │   └── en.ts         # Populated translations
│   │   ├── api/offers.ts     # Fetcher (strangler point)
│   │   └── mock-data/offers.ts  # Demo data (extracted + corrected)
│   ├── hooks/
│   │   └── use-offers.ts     # TanStack Query (useOffers, useUpdateOffer)
│   └── components/
│       ├── shell/            # AppSidebar, AppHeader, QueryProvider
│       └── offers/           # All offer components (dumb)
├── docs/
│   └── adr-001-data-fetching.md
└── package.json              # + @tanstack/react-query
```

### 2. Spec Drift Fixes

| # | File | Issue | Fix |
|---|---|---|---|
| 1 | `lib/types/offer.ts` | `OfferStatus` missing `CONFIRMED` | Added `\| "CONFIRMED"` |
| 2 | `lib/types/offer.ts` | `MarketType` had `OFFICINA`, `CARPENTERIA` | Replaced with `PRODUZIONE_SERIE`, `LAMIERA`, `OTHER` |
| 3 | `lib/types/offer.ts` | `OffersListResponse` wrapper not in spec | Removed; `fetchOffers` returns `Promise<Offer[]>` |
| 4 | `components/offers/offer-status-badge.tsx` | Missing `CONFIRMED` in `statusStyles` | Added `CONFIRMED: "bg-green-50 text-green-700 border-green-200"` |
| 5 | `components/offers/offer-filter-chips.tsx` | Missing `CONFIRMED` filter chip | Added chip with key `offer.offer.filter.confirmed` |
| 6 | `components/offers/offer-edit-form.tsx` | `MarketType` enum used wrong values | Fixed to `STAMPISTA \| PRODUZIONE_SERIE \| LAMIERA \| OTHER` |
| 7 | `components/offers/offer-edit-form.tsx` | i18n key `offer.marketType.X` | Fixed to `offer.marketType.values.X` (matches i18n_seed.json) |
| 8 | `lib/mock-data/offers.ts` | Demo data used `OFFICINA`, `CARPENTERIA` | Updated to `PRODUZIONE_SERIE`, `LAMIERA` |

### 3. Architecture Changes

| Area | Before | After |
|---|---|---|
| Data fetching | `useEffect` + `setTimeout` in page | `useQuery` in `use-offers.ts` hook |
| Mutations | `setTimeout` inside `OfferDetailDrawer` | `useMutation` via `useUpdateOffer()` |
| Mock data | Inlined in `page.tsx` (126 LOC) | Extracted to `src/lib/mock-data/offers.ts` |
| API layer | None | `src/lib/api/offers.ts` (strangler point) |
| i18n | Keys return themselves | Populated from `v0/i18n_seed.json` |
| Shell imports | `@/components/app-sidebar` | `@/components/shell/app-sidebar` |
| tsconfig `@/` | Maps to repo root `./` | Maps to `./src/` |

### 4. Component Changes

**`offer-detail-drawer.tsx`** — Dumbified:
- Removed `isSubmitting` local state (now a prop)
- Removed `setTimeout` mock submit logic
- Removed `ConfirmDialog` for delete (simplified to prop callback)
- `onSubmit(offerId, payload)` delegates to parent; parent calls `useUpdateOffer`

**`offers/page.tsx`** — Now 30 LOC (was 217):
- Calls `useOffers({})` for list data
- Calls `useUpdateOffer()` for mutations
- Passes handlers down as props

---

## Build Verification

```
✓ npx tsc --noEmit     → 0 errors
✓ npm run build        → Compiled successfully in 2.1s
  Route: /offers       → Static shell, client hydrates with TanStack Query
```

---

## Phase 3 Handoff

To connect the real backend, change **only** `src/lib/api/offers.ts`:

```typescript
// Replace mock body with:
export async function fetchOffers(params: FetchOffersParams): Promise<Offer[]> {
  const url = new URL(`${process.env.NEXT_PUBLIC_API_URL}/offers`)
  if (params.status) url.searchParams.set("status", params.status)
  const res = await fetch(url.toString())
  if (!res.ok) throw new Error(await res.text())
  return res.json()
}
```

Zero changes needed in hooks, components, or pages.

---

## Open Items

- [ ] Drift #4 (i18n key path) was also fixed in `offer-edit-form.tsx` (uses `offer.marketType.values.X` now)
- [ ] S2, S3, S5, S6 screens not yet implemented (0 BDD scenarios fully covered beyond S1/S4-list)
- [ ] `src/hooks/use-error-toast.ts` references `@/lib/i18n` — will resolve correctly via `src/lib/i18n/index.ts`
