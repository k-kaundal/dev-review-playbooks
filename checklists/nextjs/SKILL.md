# Next.js PR Review Checklist

Copy this into your PR description or use as a review guide.

---

## 🖥️ Server vs Client Components (App Router)
- [ ] `'use client'` only on components that need hooks or browser APIs
- [ ] Data fetching in Server Components, not `useEffect`
- [ ] No secrets or `server-only` imports in client files
- [ ] Client components are leaf nodes (receive data as props)

## 📡 Data Fetching
- [ ] Correct cache strategy: `no-store` / `revalidate` / static
- [ ] No serial waterfall — parallel with `Promise.all` where possible
- [ ] `loading.tsx` defined for async route segments
- [ ] `error.tsx` defined for route segments that can fail

## 🛣️ API Routes / Route Handlers
- [ ] HTTP method validated (405 for unsupported methods)
- [ ] Input validated with `zod` before use
- [ ] Auth checked before data access
- [ ] Consistent structured error responses
- [ ] No secrets in response bodies

## ⚡ Performance
- [ ] `next/image` used (not raw `<img>`)
- [ ] Images have `width` + `height` or `fill`
- [ ] `next/link` used for internal navigation
- [ ] `next/font` used for fonts
- [ ] Heavy components use `next/dynamic`

## 🔍 SEO & Accessibility
- [ ] `metadata` or `generateMetadata` exported from pages
- [ ] Correct heading hierarchy (`h1` → `h2` → `h3`)
- [ ] Images have meaningful `alt` text
- [ ] Interactive elements are keyboard accessible

## 🔷 TypeScript
- [ ] Page props typed with Next.js types
- [ ] No `any` in data fetching or API route handlers
- [ ] `params` and `searchParams` correctly typed

---

*Generated from [dev-review-playbooks](https://github.com/your-org/dev-review-playbooks)*