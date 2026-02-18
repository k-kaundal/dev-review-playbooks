---
name: springboot-kotlin-review
description: Use this skill to conduct a structured PR/code review on a Spring Boot + Kotlin codebase. Covers layered architecture, JPA, transactions, security, Kotlin idioms, and exception handling. Use after ktlint/detekt are clean.
---

# Spring Boot + Kotlin Code Review Guide

## Review Philosophy

Spring Boot Kotlin reviews must check both the Spring layer (DI, transactions, JPA) and Kotlin idioms (null safety, immutability, coroutines). A change that's architecturally correct but Kotlin-naive ships tech debt.

---

## Review Procedure

### Step 1 — Understand the Change
- Read the PR description and identify affected layers: controller / service / repository / entity / DTO / config / security
- Note any new Spring dependencies in `build.gradle.kts`

### Step 2 — Check Layered Architecture
- Controllers are thin: routing + DTO mapping only, no business logic
- Services own all business logic and are the transaction boundary
- Repositories only query/persist — no domain logic
- Entities never returned directly from controllers (mapped to DTOs first)

### Step 3 — Check JPA & Database
- `@Transactional` is on service methods, not controllers or repositories
- Read-only service methods use `@Transactional(readOnly = true)`
- Lazy loading used (`FetchType.LAZY`) — no `FetchType.EAGER` without justification
- No N+1 queries: check for loops that call repository methods per item
- `findById` results handle the null case (`orElseThrow { NotFoundException(...) }` or Kotlin `?: throw`)
- Custom queries use named parameters, never string concatenation

### Step 4 — Check Kotlin Idioms
- No `!!` (not-null assertion) — safe alternatives used (`?: throw`, `requireNotNull`, `checkNotNull`)
- `val` used over `var` everywhere possible
- `data class` used for DTOs (not entities)
- `sealed class` or `sealed interface` for domain result types
- No Java-style utility classes with static methods — use extension functions or `object`
- `when` used for exhaustive branching instead of `if/else if` chains

### Step 5 — Check Null Safety
- Nullable types (`T?`) only where null is a valid domain concept
- No `Optional<T>` in Kotlin code (use nullable types instead)
- Kotlin's null-safe operators chain correctly (`?.`, `?:`, `let`, `also`)

### Step 6 — Check Security
- Spring Security filter chain is configured for new endpoints
- New endpoints explicitly permitted or protected — no default-allow
- `@PreAuthorize` used for method-level auth where roles differ
- Passwords hashed (never stored or logged plain)
- No sensitive fields in log statements

### Step 7 — Check Exception Handling
- `@ControllerAdvice` handles exceptions globally
- Custom exceptions extend `RuntimeException` with meaningful messages
- HTTP status codes match semantics (400/401/403/404/409/500)
- Stack traces never sent to client in production profile

### Step 8 — Check Coroutines (if applicable)
- `suspend` functions don't call blocking code on the default dispatcher
- Blocking I/O wrapped in `withContext(Dispatchers.IO)`
- `flow` collected properly and not left dangling

### Step 9 — Check Tests
- Services unit-tested with Mockk (not Mockito)
- Integration tests use `@SpringBootTest` + Testcontainers for real DB
- No production database used in tests

---

## Severity Definitions

| Level | Meaning | Action |
|-------|---------|--------|
| **Critical** | SQL injection, exposed secrets, broken auth, data loss risk, `!!` on nullable DB result | Block merge |
| **Warning** | N+1 queries, wrong transaction boundary, `FetchType.EAGER`, entity returned from API | Fix before merge |
| **Suggestion** | Kotlin idiom improvements, naming, test coverage | Up to author |

---

## Review Comment Templates

**Critical — Not-null assertion on nullable result:**
```
🔴 Critical: Using `!!` on a repository result will throw NullPointerException if the record doesn't exist.
Fix:
  val entity = repository.findById(id) ?: throw NotFoundException("X with id $id not found")
```

**Warning — Missing @Transactional(readOnly = true):**
```
🟡 Warning: This service method only reads data but isn't marked @Transactional(readOnly = true).
readOnly = true allows the DB to skip dirty checking and can improve performance significantly.
```

**Warning — Entity returned from controller:**
```
🟡 Warning: Returning a JPA entity directly from a controller leaks the database schema,
may trigger lazy-loading exceptions, and makes API contracts brittle.
Fix: Map to a response DTO before returning.
```

**Suggestion — var to val:**
```
💡 Suggestion: This property can be val — it's never reassigned after initialization.
Prefer val for immutability and clearer intent.
```