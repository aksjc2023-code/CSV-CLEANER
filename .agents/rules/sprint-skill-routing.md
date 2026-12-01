---
trigger: always_on
---

# Sprint & UI Skill-Routing Rules

Never load all skills simultaneously—activate ONLY the `SKILL.md` files mapped to the active task:

- **Planning, Specs & Scope (`gravitas`, `karpathy-guidelines`)**: Surface assumptions first, lock the smallest working MVP, and define verifiable `Step -> Check` acceptance criteria before writing code.
- **Design System & Visual Direction (`ui-ux-pro-max`, `taste-skill`)**: Before building any UI, run `ui-ux-pro-max`'s `scripts/search.py` with `--design-system --persist` to generate `design-system/MASTER.md` (palette, font pairing, layout pattern, and anti-patterns) and reuse it across every page.
- **UI Components, Motion & Polish (`shadcn`, `magic-ui`, `impeccable`, `deslop-ui`)**: Build components with `shadcn` patterns, add selective hero/CTA motion via `magic-ui`, enforce typography and contrast via `impeccable`, and strictly block AI UI clichés (eyebrow tags, random accent bars, fake status pills, nested card bloat) via `deslop-ui`.
- **Frontend Architecture (`vercel-react-best-practices`, `karpathy-guidelines`)**: Eliminate request waterfalls, bundle bloat, and unnecessary client re-renders.
- **Database & Schema (`supabase-postgres-best-practices`, `karpathy-guidelines`)**: Model normalized tables, composite indexes, and Row-Level Security (RLS) policies.
- **Auth & Access Control (`better-auth-best-practices`, `agent-shield`)**: Implement OAuth/session flows and RBAC without custom auth boilerplate or exposed secrets.
- **Backend, APIs & AI Pipelines (`backend-patterns`, `python-patterns`, `karpathy-guidelines`)**: Build clean service/repository layers, typed contracts, async pipelines, and modern idiomatic Python/TS without verbose legacy wrappers.
