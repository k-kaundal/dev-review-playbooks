---
name: nextjs-review
description: Use this skill to conduct a structured PR/code review on a Next.js codebase (App Router or Pages Router). Covers Server vs Client components, data fetching, performance, security, and routing. Use after linting is clean.
---

# Next.js Code Review Guide

## Review Philosophy

Next.js sits at the intersection of frontend and backend. A good review must check both:
- **Rendering correctness** — right data at the right time, in the right component type
- **Performance** — bundle size, image optimization, caching strategy
- **Security** — secrets staying server-side, validated API inputs

---

## Review Procedure

### Step 1 — Identify the Router
Confirm whether the PR uses **App Router** (`app/`) or **Pages Router** (`pages/`). Apply the relevant checklist below.

### Step 2 — App Router: Server vs Client Boundary
- `'use client'` is only on components that need hooks or browser APIs
- Data fetching happens in Server Components (`async` component functions), not `useEffect`
- Client components receive data as props — they don't fetch independently
- No secrets or server-only imports (`server-only` package) in client files

### Step 3 — Data Fetching Strategy
- Static data uses `fetch()` with no special options (cached by default)
- Dynamic data uses `fetch('...', { cache: 'no-store' })`
- Revalidated data uses `fetch('...', { next: { revalidate: N } })`
- Multiple fetches are parallel with `Promise.all` — no serial waterfalls
- `loading.tsx` and `error.tsx` exist for route segments with async data

### Step 4 — API Routes / Route Handlers
- HTTP method validated and rejected if unsupported (`405 Method Not Allowed`)
- Input validated with `zod` before processing
- Auth checked before any data access
- Errors return consistent structured JSON (not HTML error pages)
- No secrets in response bodies or error messages

### Step 5 — Performance
- `<Image>` used instead of `<img>` for all user-facing images
- Images have `width` + `height` or `fill` prop
- `<Link>` used for all internal navigation
- `next/font` used for fonts (not CSS `@import`)
- Heavy components code-split with `next/dynamic`
- Bundle analyzer run for significant new dependencies

### Step 6 — SEO & Accessibility
- `metadata` or `generateMetadata` exported from every page
- Heading hierarchy correct (`h1` → `h2` → `h3`)
- Interactive elements keyboard accessible
- Images have meaningful `alt` text

### Step 7 — TypeScript
- Page/layout props typed with Next.js types (`PageProps`, `LayoutProps`)
- `params` and `searchParams` typed correctly in App Router
- No `any` in data fetching functions

---

## Severity Definitions

| Level | Meaning | Action |
|-------|---------|--------|
| **Critical** | Secret exposed client-side, broken auth, runtime crash | Block merge |
| **Warning** | Wrong component type, missing validation, performance regression | Fix before merge |
| **Suggestion** | SEO, a11y, minor optimization, naming | Up to author |

---

## Review Comment Templates

**Critical — Secret in client component:**
```
🔴 Critical: This file has 'use client' and imports/uses an API key or secret.
Client components are shipped to the browser — this secret will be publicly visible.
Fix: Move data fetching to a Server Component or a Route Handler, and pass only the result as a prop.
```

**Warning — useEffect for data fetching:**
```
🟡 Warning: Fetching data in useEffect causes a client-side waterfall and flash of empty content.
In App Router, fetch in a Server Component async function instead.
In Pages Router, use getServerSideProps or getStaticProps.
```

**Warning — Raw <img> tag:**
```
🟡 Warning: Use next/image instead of <img>.
next/image provides automatic lazy loading, format optimization (WebP/AVIF), and responsive sizing.
```

**Suggestion — Missing loading.tsx:**
```
💡 Suggestion: This route segment has async data fetching but no loading.tsx.
Adding one gives users instant feedback while data loads, improving perceived performance.
```