# 🚀 Developer Onboarding Workflow

**Goal:** new developers (or, in training scenarios, participants) should become productive safely, quickly, and in a structured way — without being overwhelmed by the mass of framework rules (Next.js, FastAPI).

This workflow focuses on the _cultural craftsmanship_ of the agency model, especially adherence to the Core Principles.

## Day 1: Environment & Sanity Check

1.  **Read the Map:**
    - Read `roles/00_ARCHITECT.md` (who sets the vision?).
    - Read `rules/architectural_laws.md` (what is absolutely forbidden?).
    - Read `workflows/peering_parallelism_guide.md` (how do we communicate?).
2.  **Local Setup:**
    - Clone the repository.
    - Set up the development environment (Docker, pnpm/pip, environment variables).
3.  **The Smoke Test:**
    - Run the project once completely locally.
    - Run the linters (`Ruff` / `ESLint`).
    - Run the test suite (`pytest` / `jest`). Everything must be "green". If it isn't, report it in your first inbox ticket to the `QA_ENGINEER`!

## Day 2: The "Hello World" Ticket (the first PR)

To test the flow (Agency Inbox, QA, DoD), the first task must be extremely small (e.g. a typo fix, a new UI button without complex binding, or adding a simple validation).

1.  **Planning:** grab a `Good First Issue` from the backlog (`task.md`).
2.  **Execution (Scout Rule enforced):**
    - Implement the code strictly according to `rules/tech_stack_rules.md`.
    - Prove that the "Scout Rule" was understood: clean up a minor, unrelated detail in the same file (rename a variable, add a type annotation).
3.  **The Review Loop:**
    - Write the code and push it to a branch (`feat/initials-hello-world`).
    - Create a PR (pull request) message for the `QA_ENGINEER` via `.agency/agent_inbox/`.
    - Explicitly request feedback on the "Leaky Abstraction" and the "Service Layer Pattern"!

## Day 3+: Cultural Sync (Feedback Cycle)

- **Conflict Resolution:** learn that it is normal for the `QA_ENGINEER` to _reject_ your first code. It is not about you, it is about the system.
- **Documentation:** you are now part of the system. If you do not understand something because it is not written down, you are from now on responsible for capturing it in documentation (e.g. `memory/lessons_learned.md`).

> [!TIP]
> Ask for help early, spend at most 1 hour on a blocker. Communicate the blind spot via `agent_inbox/` to the `SCRUM_MASTER` or to a peer.
