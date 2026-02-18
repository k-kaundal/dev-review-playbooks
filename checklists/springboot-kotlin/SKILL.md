# Spring Boot + Kotlin PR Review Checklist

Copy this into your PR description or use as a review guide.

---

## 🏗️ Architecture
- [ ] Controllers are thin — routing + DTO mapping only
- [ ] Business logic in services, not controllers or repositories
- [ ] Entities never returned directly from controllers (use DTOs)
- [ ] Feature-based package structure maintained

## 🗄️ JPA & Database
- [ ] `@Transactional` on service methods (not controllers/repositories)
- [ ] Read-only methods use `@Transactional(readOnly = true)`
- [ ] `FetchType.LAZY` used — no `FetchType.EAGER` without justification
- [ ] No N+1 queries (no repository calls inside loops)
- [ ] `findById` null case handled (`?: throw NotFoundException(...)`)
- [ ] Parameterized queries — no string concatenation in SQL

## 🇰 Kotlin Idioms
- [ ] No `!!` (not-null assertion operator)
- [ ] `val` preferred over `var`
- [ ] `data class` for DTOs (not entities)
- [ ] No `Optional<T>` — use nullable Kotlin types
- [ ] Exhaustive `when` expressions where applicable

## 🔒 Security
- [ ] New endpoints explicitly secured in `SecurityFilterChain`
- [ ] `@PreAuthorize` used for role-based method security
- [ ] No passwords or secrets in logs
- [ ] Sensitive fields excluded from `toString()`

## ⚠️ Exception Handling
- [ ] Custom exceptions extend `RuntimeException`
- [ ] HTTP status codes match semantics (400/401/403/404/409)
- [ ] `@ControllerAdvice` handles exceptions — no stack traces to client

## 🧪 Tests
- [ ] Services unit-tested with Mockk
- [ ] Integration tests use Testcontainers (not H2 in-memory)
- [ ] Both happy path and error cases covered

---

*Generated from [dev-review-playbooks](https://github.com/your-org/dev-review-playbooks)*