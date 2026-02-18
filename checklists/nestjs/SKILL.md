# NestJS PR Review Checklist

Copy this into your PR description or use as a review guide.

---

## 🏗️ Architecture
- [ ] Business logic is in services, not controllers or repositories
- [ ] Feature has its own module (not dumped into AppModule)
- [ ] No circular module dependencies
- [ ] Module only exports what other modules actually need

## 🎮 Controllers
- [ ] Controller only routes + maps DTOs — no domain logic
- [ ] All inputs typed with DTOs (no plain `any` or `object`)
- [ ] `ValidationPipe` applied (globally or at controller level)
- [ ] Correct HTTP methods and status codes
- [ ] Guards applied to protected routes
- [ ] Swagger `@ApiOperation` / `@ApiResponse` decorators present

## ⚙️ Services
- [ ] All `async` methods properly `await` all promises
- [ ] No floating promises
- [ ] Errors use NestJS exceptions (`NotFoundException`, `BadRequestException`, etc.)
- [ ] No `try/catch` that silently swallows errors

## 📦 DTOs
- [ ] `class-validator` decorators on all fields
- [ ] `@IsOptional()` not misused on required fields
- [ ] Separate request DTO and response DTO where needed
- [ ] `@ApiProperty()` for Swagger

## 🔒 Security
- [ ] Auth guard applied to all protected endpoints
- [ ] No secrets via `process.env` directly — use `ConfigService`
- [ ] No sensitive data in logs

## 🧪 Tests
- [ ] New services have unit tests
- [ ] Happy path + error/edge cases covered
- [ ] `Test.createTestingModule` used (not manual instantiation)

---

*Generated from [dev-review-playbooks](https://github.com/your-org/dev-review-playbooks)*