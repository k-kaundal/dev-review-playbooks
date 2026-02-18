# Contributing to dev-review-playbooks

Thanks for wanting to improve these playbooks! Here's how to do it well.

---

## What We're Building

Each playbook is a `SKILL.md` file that teaches Claude (or a human reviewer) how to review a specific tech stack. The goal is **actionable, opinionated, and specific** — not vague generic advice.

Good playbook content:
- Concrete ESLint/linting config snippets that actually work
- Named antipatterns with a "why it's bad" and a "how to fix it"
- Checklists that can be read in a PR review in under 5 minutes

---

## Folder Conventions

```
linting/<stack>/SKILL.md          # Tool setup, config files, run commands
review/<stack>/SKILL.md           # Review procedure, what to look for, severity levels
checklists/<stack>/CHECKLIST.md   # Condensed checklist, printable / linkable
examples/<stack>/                 # Annotated good vs bad code samples
  ├── bad-example.ts / .kt
  ├── good-example.ts / .kt
  └── REVIEW.md                   # Narrative explaining the differences
```

---

## Adding a New Stack

1. Create the four folders: `linting/<stack>`, `review/<stack>`, `checklists/<stack>`, `examples/<stack>`
2. Follow the existing `SKILL.md` structure (frontmatter → overview → quick reference → setup → checklist → antipatterns → output format)
3. Add the stack to the table in `README.md`
4. Add at least one example with a bad and good version
5. Open a PR — the CI workflow will validate your files

---

## Improving an Existing Skill

- **Updating a lint rule**: Explain why the rule matters in a comment in the config
- **Adding an antipattern**: Include the pattern name, why it's bad, and a code fix
- **Fixing wrong advice**: Open an issue first if it's a significant change, so we can discuss

---

## PR Checklist

Before opening a PR, make sure:

- [ ] `SKILL.md` has valid YAML frontmatter (`name`, `description`)
- [ ] All code blocks specify a language (` ```ts `, ` ```kotlin `, ` ```bash `, etc.)
- [ ] New stacks have entries in all four folders (`linting/`, `review/`, `checklists/`, `examples/`)
- [ ] `README.md` table updated if adding a new stack
- [ ] CI passes (skill validation + markdown lint)

---

## Style Guide

- Write for a senior developer who is **new to this specific stack**
- Prefer showing code over describing code
- Antipattern tables should always have three columns: Antipattern | Why It's Bad | Fix
- Severity levels in review output: **Critical** / **Warning** / **Suggestion** (consistent across all skills)
- Keep SKILL.md files under ~300 lines — link to external docs for deep dives

---

## Questions?

Open an issue and tag it `question`. We'll answer and update the docs if it's a common confusion.