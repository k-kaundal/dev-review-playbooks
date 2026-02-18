---
name: nestjs-review
description: Use this skill to conduct a structured PR/code review on a NestJS codebase. Covers architecture, DI, validation, security, async patterns, and exception handling. Use after linting is clean.
---

# NestJS Code Review Guide

## Review Philosophy

A good NestJS review checks three things in order:
1. **Correctness** — Does it work safely without bugs or crashes?
2. **Architecture** — Is responsibility in the right layer?
3. **Maintainability** — Is it readable, testable, and consistent?

---

## Review Procedure

### Step 1 — Understand the Change
- Read the PR description first
- Identify which layers are touched: module / controller / service / repository / DTO / guard
- Note any new dependencies added to `package.json`

### Step 2 — Check Architecture
- Is business logic in the service (not controller or repository)?
- Are new features in their own module, or dumped into an existing one?
- Are circular dependencies introduced? Run `npx madge --circular src/` to confirm

### Step 3 — Check Inputs & Validation
- Is every controller input typed with a DTO?
- Does the DTO use `class-validator` decorators?
- Is `ValidationPipe` applied globally or at the controller level?
- Are path params and query params validated too?

### Step 4 — Check Async Safety
- Every `async` method properly `await`s all promises
- No floating promises (`.then()` without `await` or `.catch()`)
- RxJS Observables are properly converted with `lastValueFrom` if needed

### Step 5 — Check Exception Handling
- Business errors use NestJS built-in exceptions (`NotFoundException`, `BadRequestException`, etc.)
- Global exception filter is in place
- No raw `throw new Error()` in controllers or services
- `try/catch` blocks don't silently swallow errors

### Step 6 — Check Security
- Protected routes have guards (`@UseGuards`)
- Auth guard applied at module or controller level — not per-route as an afterthought
- No sensitive data logged
- Config accessed via `ConfigService`, not `process.env`

### Step 7 — Check Tests
- New services have unit tests
- New controllers have `@WebMvcTest` equivalent (`@Controller` + `supertest`)
- Mocks use NestJS testing utilities (`Test.createTestingModule`)

---

## Severity Definitions

| Level | Meaning | Action |
|-------|---------|--------|
| **Critical** | Security hole, data loss risk, broken DI, unhandled promise | Block merge |
| **Warning** | Wrong layer, missing validation, type safety gap | Fix before merge |
| **Suggestion** | Naming, docs, test coverage, minor style | Up to author |

---

## Review Comment Templates

**Critical — Missing validation:**
```
🔴 Critical: This endpoint accepts user input without a DTO or ValidationPipe.
Malformed input will reach the service layer and may cause runtime errors or DB corruption.
Fix: Create a `CreateXxxDto` with class-validator decorators and apply `@Body(new ValidationPipe())`.
```

**Warning — Business logic in controller:**
```
🟡 Warning: This logic belongs in the service, not the controller.
Controllers should only handle routing, status codes, and DTO mapping.
Move `[describe logic]` to `XxxService`.
```

**Suggestion — Missing return type:**
```
💡 Suggestion: Add an explicit return type to this async method.
TypeScript can infer it, but explicit types make intent clearer and catch future regressions.
```