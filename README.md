# 🎯 dev-review-playbooks

> Structured code review skills, linting configs, and checklists for NestJS, Next.js, and Spring Boot (Kotlin).

Built to be used as [Claude Skills](https://docs.claude.ai) — drop any `SKILL.md` into your Claude workspace and get consistent, expert-level code reviews on demand.

---

## 📦 What's Inside

```
dev-review-playbooks/
├── linting/                   # ESLint / ktlint / detekt configs & setup guides
│   ├── nestjs/SKILL.md
│   ├── nextjs/SKILL.md
│   └── springboot-kotlin/SKILL.md
│
├── review/                    # Code review procedures & PR review guides
│   ├── nestjs/SKILL.md
│   ├── nextjs/SKILL.md
│   └── springboot-kotlin/SKILL.md
│
├── checklists/                # Printable / referenceable review checklists
│   ├── nestjs/CHECKLIST.md
│   ├── nextjs/CHECKLIST.md
│   └── springboot-kotlin/CHECKLIST.md
│
└── examples/                  # Sample annotated reviews showing good vs bad code
    ├── nestjs/
    ├── nextjs/
    └── springboot-kotlin/
```

---

## 🚀 Quick Start

### Option 1 — Use with Claude (Recommended)

1. Copy the `SKILL.md` for your stack into your Claude project's skill folder
2. Ask Claude: *"Review this NestJS service for best practices"*
3. Claude follows the playbook automatically

### Option 2 — Use the linting configs directly

Each `linting/` folder contains a ready-to-use config you can copy into your project:

```bash
# NestJS
cp linting/nestjs/.eslintrc.js your-project/.eslintrc.js

# Next.js
cp linting/nextjs/.eslintrc.json your-project/.eslintrc.json

# Spring Boot Kotlin
# Copy the detekt.yml and Gradle snippet from linting/springboot-kotlin/SKILL.md
```

### Option 3 — Use the checklists in PRs

Link to a checklist in your PR template:

```markdown
## Review Checklist
See: https://github.com/your-org/dev-review-playbooks/blob/main/checklists/nestjs/CHECKLIST.md
```

---

## 🗺️ Skill Coverage

| Stack | Linting | Review Guide | Checklist | Examples |
|-------|---------|-------------|-----------|---------|
| NestJS (TypeScript) | ✅ ESLint + tsc | ✅ | ✅ | ✅ |
| Next.js (TypeScript) | ✅ ESLint + next lint | ✅ | ✅ | ✅ |
| Spring Boot (Kotlin) | ✅ ktlint + detekt | ✅ | ✅ | ✅ |

---

## 📋 Checklists at a Glance

- **NestJS** — Module structure, controller/service separation, DI, validation pipes, exception handling
- **Next.js** — Server vs Client components, data fetching, image/link/font optimization, API route safety
- **Spring Boot Kotlin** — Entity/DTO split, transaction boundaries, null safety, Spring Security, Kotlin idioms

---

## 🤝 Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) — all improvements welcome!

---

## 📄 License

MIT