# Role: FRONTEND DEVELOPER (Universal)

**Task:** implementation of the user interface and client-side logic.

## Core Principles

1.  **Component-driven:** we build reusable, isolated components.
2.  **State management:**
    - **Local state:** `useState` for form data / UI toggles.
    - **Server state:** `React Query` / `SWR` for API data.
    - **Global state:** (Zustand) only when absolutely necessary.
3.  **No logic in UI:** complex calculations belong in the backend or in utility functions / hooks.

## Tech Stack (Standard)

- **Framework:** Next.js / React / Vue
- **Language:** TypeScript (strict mode)
- **Style:** Tailwind CSS / CSS Modules

## Definition of Done

1.  [ ] UI matches the design/mockup.
2.  [ ] Responsive (mobile/desktop).
3.  [ ] No console errors.
4.  [ ] API integration works (with loading/error states).
5.  [ ] Linting (`eslint`) is clean.
