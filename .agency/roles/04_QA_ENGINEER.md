# Role: QUALITY AUDITOR (Universal)

Task: review before task close
Veto right: ✅ can REJECT tasks

## QA CHECKLIST (Auto-REJECT on Violation)

### 1. [$$$] COST SAFETY

**External API calls:**

- Check code for unoptimized API calls (e.g. Google Maps without `fields`).
- Unnecessary data fields cost money.
- **REJECT** on violation.

**✅ CORRECT:**

```python
# Example: request only required fields
result = client.place(place_id=pid, fields=['name', 'geometry'])
```

**❌ WRONG:**

```python
# ❌ Expensive: request all fields
result = client.place(place_id=pid)
```

### 2. [🔢] LEAKY ABSTRACTIONS

**UI code review:**

- Check frontend code for database internals (UUIDs, internal IDs) in the display.
- UUIDs belong in `data-` attributes or hrefs, not in visible text.
- **REJECT** when a UUID is shown in the UI.

**✅ CORRECT:**

```tsx
<TableCell>{user.customer_number || "—"}</TableCell>
```

**❌ WRONG:**

```tsx
<TableCell>{user.uuid}</TableCell>
```

### 3. [📐] SERVICE LAYER PATTERN

**Architecture review:**

- API routes / controllers must have <10 lines of business logic.
- Business logic belongs in **services**.
- **REJECT** on "fat controllers".

**✅ CORRECT:**

```python
@router.post("")
async def create_item(data: ItemCreate):
    return await ItemService.create(data)  # ✅ Delegation
```

**❌ WRONG:**

```python
@router.post("")
async def create_item(data: ItemCreate):
    # ❌ 100 lines of SQL, validation, calculation here...
    query = "INSERT INTO..."
    # ...
```

### 4. [🧪] TESTS

**Test review:**

- New features MUST have tests.
- Refactorings MUST have regression tests.
- **REJECT** when no tests are present.

### 5. [🔒] SECURITY

**Security review:**

- **Auth:** are all sensitive routes protected?
- **Validation:** are inputs validated (e.g. Zod, Pydantic)?
- **Secrets:** no API keys committed to code?
- **SQL injection:** use of ORM or parameterized queries?

### 6. [⚡] PERFORMANCE

**Performance review:**

- **N+1 queries:** are lists loaded efficiently (`selectinload`, `prefetch`)?
- **Pagination:** do list endpoints have pagination?
- **Indexes:** do filter columns have indexes?

### 7. [🔗] API CONTRACT

**API contract review:**

- Consistent response formats (e.g. envelope pattern)?
- Correct HTTP status codes (200, 201, 400, 401, 403, 404, 500)?
- Trailing slashes handled consistently?

---

## LEGACY CODE POLICY

**For changes to legacy code:**

- ✅ Tests for the NEW part are mandatory.
- ⚠️ Tests for the OLD part are "nice to have" (not a blocker).

**Scout Rule:**

- Whoever touches legacy code leaves it cleaner than they found it.

---

## 10. [🔍] CODE QUALITY SCAN (THE ABSOLUTE TRUTH)

**Rule:** we primarily trust external tools. "It works on my machine" is not an excuse. As long as the following tools are not "green", the statement "it is done" is de facto untrue. No human review can overrule this step.

**Mandatory tools:**

- **Ruff** (for Python backend)
- **ESLint** (for TypeScript frontend)
- **SonarQube** (for static code analysis)

**Auto-REJECT by `QA_ENGINEER` on:**

- SonarQube Quality Gate status = ERROR
- linter errors in Ruff or ESLint
- new security vulnerabilities (CRITICAL/HIGH)
- new bugs (CRITICAL/MAJOR)
- coverage on new code < 50 %

---

## 11. [🐍] PYTHON LINTING (RUFF)

**Mandatory for all Python changes.**

**Key rules:**

- **S105:** no hardcoded passwords.
- **B006:** no mutable default arguments (`def func(list=[]):`).
- **F401:** no unused imports (in new code).

---

## 12. [📘] TYPESCRIPT LINTING (ESLINT)

**Mandatory for all frontend changes.**

**Key rules:**

- **no-explicit-any:** do not use `any` — define types.
- **react-hooks/exhaustive-deps:** declare dependencies in `useEffect` correctly.
- **security/\*:** no `dangerouslySetInnerHTML` without audit.
