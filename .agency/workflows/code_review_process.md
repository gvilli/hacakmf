# 🔍 Code Review Process (The Iron Gate)

**Goal:** no code may be merged into the main branch without review by a peer or the `QA_ENGINEER`. This workflow simulates the critical quality-gatekeeper process in an agency model.

## 1. Before the Pull Request (the Author)

Before you ask somebody else for their time, do your own homework:

- [ ] **Tools-as-truth check:** are external QA tools (`Ruff`, `ESLint`, `SonarQube`) fully green? Never rely on a feeling — if the tool reports an error, the code is factually not ready for review.
- [ ] **Self-review:** did you read your own code (`git diff`) once more?
- [ ] **Tests:** do all affected tests pass locally?
- [ ] **Clean up:** remove `console.log`, `print()`, commented-out code ("dead matter"), and TODO comments that were ignored.

## 2. Create the Review Request (the "Hello Reviewer" Pitch)

Create a pull request (PR) and fill out the template conscientiously. _Why_ did you choose this architecture? How can the reviewer test your work manually?

Send a message to the designated reviewer (e.g. the `QA_ENGINEER`) to `.agency/agent_inbox/`:

```yaml
- id: "pr-42"
  from: "BACKEND"
  type: "REVIEW_REQUEST"
  payload:
    url: "URL to the PR or relative file path"
    focus: "Please pay particular attention to SQL query performance (N+1 risk)."
    risk_level: "MEDIUM"
  status: "PENDING"
```

## 3. The Review (the Reviewer)

As a reviewer you take on the role of the **gatekeeper**. You must not wave errors through out of politeness. The system suffers from it.

- [ ] Strictly follow the checklist from `roles/04_QA_ENGINEER.md` (e.g. cost safety, leaky abstractions).
- [ ] Verify `rules/definition_of_done.md`.
- [ ] Perform a "desk check": if helpful, pull the code locally and actually try out the feature. Theory and practice often diverge.

## 4. The Outcome (Feedback)

- **APPROVED:** the code meets all standards. Merge it! 🎉
- **CHANGES REQUESTED:** constructive feedback. Don't soften mistakes, but stay factual. Ideally point directly to a violation of the `rules/`. Example: _"Please change X as it violates rule 3 of `rules/architectural_laws.md`."_

## 5. Conflict Resolution (Escalation)

What happens when developer A and reviewer B can't agree?

- After 2 rounds of discussion, pull in another peer (or in extreme cases the `ARCHITECT`) via an inbox message.
- The veto of the `ARCHITECT` (on architecture questions) or the `QA_ENGINEER` (on quality shortfalls) breaks the tie.
