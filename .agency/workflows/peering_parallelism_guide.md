# 🤝 Peering & Parallelism Guide

**Goal:** multiple AI agents work simultaneously on the same project without stepping on each other's toes.

## 🚦 When Does Parallel Work? (Matrix)

| Scenario          | Agent A     | Agent B     | Safe?   | Condition                                            |
| :---------------- | :---------- | :---------- | :------ | :--------------------------------------------------- |
| **Full Stack**    | Backend     | Frontend    | ✅ YES  | API spec must exist up front. Frontend uses mocks.   |
| **Audit**         | Docs        | Security    | ✅ YES  | Read-only access to code.                            |
| **TDD**           | Test Dev    | Implementer | ✅ YES  | Tests are written, implementation follows.           |
| **Feature + Fix** | Feature Dev | Bugfixer    | ⚠️ MAYBE | Only if different files are affected.                |
| **Refactoring**   | Janitor     | Feature Dev | 🔴 NO   | High conflict risk.                                  |

## 🛠️ The Inbox Pattern (Technique)

Since agents (for now) cannot chat directly, we use the filesystem as a message queue.

### 1. Structure

`.agency/agent_inbox/` contains YAML files per agent.

### 2. Sending a Message

Agent A writes to `agent_inbox/AGENT_B.yml`:

```yaml
- id: "msg-123"
  from: "BACKEND"
  type: "REVIEW_REQUEST"
  payload:
    file: "backend/api/orders.py"
    notes: "Please check for N+1 queries"
  status: "PENDING"
```

### 3. Receiving a Message

Agent B reads its inbox on startup, processes `PENDING` messages, and sets them to `DONE`.

### 4. Replying

Agent B writes the result back to `agent_inbox/BACKEND.yml`:

```yaml
- id: "msg-124"
  from: "QA_ENGINEER" # (as agent B)
  type: "REVIEW_RESULT"
  payload:
    file: "backend/api/orders.py"
    status: "APPROVED"
  status: "PENDING"
```

## 🔄 Peer Review Protocol

1.  **Self-Review:** before committing code, read it yourself once more (`git diff`).
2.  **Cross-Review:** if you are unsure or making critical changes, ask another agent for a review via the inbox.
3.  **Merge:** merge only when CI is green AND (for critical tasks) a peer review has been "APPROVED".
