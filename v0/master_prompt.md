# Master Prompt — Sales Configurator App v0

_Role: 13_DESIGN_TRANSLATOR · Phase 2A · Updated: 2026-04-29_
_This file is the reusable frame for every v0 iteration prompt (Parts 2B.1–2B.5)._
_It must NOT be modified between iterations. Bugfixes require a version comment._

---

## How to use this file

1. Copy the entire **Frame Prompt** section below.
2. Replace `[ITERATION_TASK]` with the screen description from `v0/screen_inventory.md`.
3. Replace `[RELEVANT_SCHEMAS]` with the relevant schema slices from `v0/data_contract.json`.
4. Paste the assembled prompt into v0.app (or Figma Make).

Do **not** paste the full `data_contract.json` or `i18n_seed.json` as context — paste only the slices named in the iteration task.

---

## Frame Prompt

```
You are building a screen for the **Sales Configurator App** — a mobile-first web app
that lets sales reps configure and quote WORKPLAN software licences at the customer site.

─────────────────────────────────────────────
STYLE DIRECTIVE
─────────────────────────────────────────────
Design language: GitHub / Apple — clean, minimal, professional.
- Generous whitespace: at least 24 px between sections, 16 px between elements.
- Typography: system font stack, clear hierarchy (large page title, medium section
  headings, small labels above inputs).
- Colour: neutral background (white / zinc-50), one accent colour (blue-600 / indigo-600)
  for primary actions only; status badges use semantic colours
  (grey = DRAFT, amber = PENDING_APPROVAL, green = CONFIRMED / NOTIFIED).
- No gradients, no shadows heavier than shadow-sm, no decorative illustrations.
- Mobile-first: designed at 390 px wide, must also render cleanly at 1280 px.

─────────────────────────────────────────────
TECH-STACK CORSET — follow exactly, no exceptions
─────────────────────────────────────────────
- Framework:    Next.js 14+ App Router (TypeScript).
- UI library:   shadcn/ui ONLY — no other component library (no MUI, Mantine, Chakra…).
- Icons:        lucide-react ONLY.
- Styling:      Tailwind CSS utility classes for all layout and spacing.
- No other third-party UI dependencies are permitted.

─────────────────────────────────────────────
i18n RULE — no hardcoded strings
─────────────────────────────────────────────
Every visible string in the component must come from the i18n helper.
Pattern: `t('context.entity.variant')` where keys match v0/i18n_seed.json exactly.
Examples:
  - Page title "Offers"         → t('nav.offers')
  - Button "Confirm Offer"      → t('offer.actions.confirm')
  - Status badge "Draft"        → t('offer.offer.status.DRAFT')
  - Empty state "No Line Items" → t('offer.lineItem.empty')
Do NOT hardcode any label, placeholder, tooltip, or error message.
Mock the translation function as: const t = (key: string) => key  (for the prototype).

─────────────────────────────────────────────
DUMB-COMPONENTS RULE
─────────────────────────────────────────────
- Components receive ALL their data via typed props.
- No `fetch()`, `axios`, `useEffect` for data fetching, or SWR/React Query calls
  inside any component in this iteration.
- No global state management (no Zustand, Redux, MobX, Jotai, Recoil).
- If a Server Component needs to fetch, use a placeholder:
    const data = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/…`).then(r => r.json())
  where NEXT_PUBLIC_API_URL is the only allowed API base constant.
- All TypeScript interfaces must be derived directly from [RELEVANT_SCHEMAS].

─────────────────────────────────────────────
API PLACEHOLDER
─────────────────────────────────────────────
Base URL constant (env var, never hardcoded):
    process.env.NEXT_PUBLIC_API_URL   // e.g. http://localhost:3001/api/v1

─────────────────────────────────────────────
ITERATION TASK
─────────────────────────────────────────────
[ITERATION_TASK]

─────────────────────────────────────────────
RELEVANT SCHEMAS (paste the JSON slices here)
─────────────────────────────────────────────
[RELEVANT_SCHEMAS]

─────────────────────────────────────────────
DELIVERABLE
─────────────────────────────────────────────
Produce:
1. A single Next.js page file (or a small set of composable components if justified).
2. Typed TypeScript interfaces for every schema used.
3. All four critical UI states implemented: Empty, Loading (skeleton), Error, Success.
4. No hardcoded strings — all copy via t().
5. No API calls inside components — dumb props only.
```

---

## Iteration schedule (reference)

| Iteration | Screen(s) | Schema slices | BDD scenarios |
|---|---|---|---|
| **2B.1** | S1 Offer List | `Offer`, `OfferStatus` | — |
| **2B.2** | S2 Customer Header + S3 Offer Configuration | `CustomerHeader`, `MarketType`, `Module`, `ProductFamily`, `DependencyRule`, `ValidationViolation`, `LineItem` | Scenario 1, 2, 5 |
| **2B.3** | S4 Offer Pricing & Confirm + S5 Confirmation Result | `Offer`, `LineItem`, `Order`, `OrderStatus` | Scenario 1, 3, 8 |
| **2B.4** | S6 Order Detail | `Order`, `LineItem`, `CustomerHeader`, `OrderStatus` | Scenario 7 |
| **2B.5** | Cross-cutting: error states, PENDING_APPROVAL banner, empty states | `ProblemDetails`, `ValidationViolation` | Scenario 2, 3, 5, 6 |

---

## Guardrails (Design Translator → v0)

- If v0 introduces a UI element that appears in **neither** `screen_inventory.md` **nor** `specs/glossary.md`, issue a control prompt to bring it back to spec — do not accept the drift.
- If v0 hardcodes a string (label, status, error), return iteration with the i18n rule.
- If v0 adds a component library other than shadcn/ui, reject it.
- If v0 changes a schema field name (e.g. `endUserPrice` → `finalPrice`), reject it — the field name must match `data_contract.json` exactly so Phase 3 backend can connect without mapping.
