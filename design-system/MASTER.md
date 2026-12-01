# CleanCSV — Design System Master File

**Project:** CleanCSV (Messy CSV Cleaner)
**Mode:** Operate & Persuade Hybrid (Landing Dropzone + Data-Dense Audit Workspace)
**Design Dials:** Motion 6/10 (60fps GPU-Only) | Density 7/10 (Dashboard Standard)
**Source Alignment:** Derived from `ui-ux-pro-max` (`design-system/cleancsv/MASTER.md`) and pinned to the user's 4 CleanCSV visual reference screens.

---

## 1. Color Tokens (Light & Dark Mode)

### Light Mode (`:root`)
| Token | Hex / Value | Usage |
|---|---|---|
| `--bg-canvas` | `#F4FAF7` | Soft cool-mint page canvas |
| `--bg-surface` | `#FFFFFF` | Primary cards, tables, navbar pill |
| `--bg-surface-subtle` | `#F8FAFC` | Table headers, secondary panels |
| `--bg-sidebar` | `#0F172A` | Fixed midnight-navy navigation rail |
| `--bg-sidebar-elevated` | `#162238` | Sidebar promo card & hover states |
| `--text-primary` | `#0F172A` | Headings & primary cell values (16:1 contrast) |
| `--text-secondary` | `#475569` | Subtitles, metadata, labels (7.2:1 contrast) |
| `--text-on-sidebar` | `#CBD5E1` | Inactive sidebar labels |
| `--accent-primary` | `#059669` | Primary emerald buttons & active nav pill |
| `--accent-primary-hover` | `#047857` | Hover emerald CTA |
| `--accent-bright` | `#10B981` | Chart accents, quality ring, hero emphasis |
| `--border-subtle` | `#E2E8F0` | Hairline 1px card & table borders |
| `--border-emerald` | `#A7F3D0` | Success banner & dropzone active border |

### Semantic Status & Issue Tints
| Issue / Status Category | Tint Background | Accent Ink | Border |
|---|---|---|---|
| **Duplicates (`BLUE`)** | `#EFF6FF` | `#2563EB` | `#BFDBFE` |
| **Blanks & Invalid (`ROSE`)** | `#FEF2F2` | `#DC2626` | `#FECACA` |
| **Dates (`VIOLET`)** | `#F5F3FF` | `#7C3AED` | `#DDD6FE` |
| **Phones & Success (`EMERALD`)** | `#ECFDF5` | `#059669` | `#A7F3D0` |
| **Ambiguity Warning (`AMBER`)** | `#FFFBEB` | `#B45309` | `#FDE68A` |

### Dark Mode (`[data-theme="dark"]`)
| Token | Hex / Value | Usage |
|---|---|---|
| `--bg-canvas` | `#0B1220` | Deep slate-navy canvas |
| `--bg-surface` | `#111C2E` | Elevated dark card surfaces |
| `--bg-surface-subtle` | `#162338` | Table headers & nested inputs |
| `--text-primary` | `#F1F5F9` | High-contrast body & headings |
| `--text-secondary` | `#94A3B8` | Muted labels (>= 4.5:1 contrast) |
| `--border-subtle` | `#1E293B` | Subtle dark borders |
| `--accent-primary` | `#10B981` | Emerald CTAs & active indicators |

---

## 2. Typography & Scale
- **UI & Headings:** `'Plus Jakarta Sans', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif`
- **Tabular Data & Diffs:** `'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`
- **Tabular Numerics:** `font-variant-numeric: tabular-nums` enforced on all KPIs, row numbers, byte sizes, and charts.
- **Minimum Body Size:** `14px` UI body, `13px` dense table cells (never `< 12px` for readable content).

---

## 3. 60fps Performance & Motion Contract
1. **GPU-Composited Properties Only:** All transitions, view swaps, card hovers, and bar reveals animate ONLY `transform` and `opacity` (plus SVG `stroke-dashoffset` for the Data Quality Donut Ring). Never animate `width`, `height`, `top`, `left`, or `box-shadow` directly on large containers.
2. **View Transitions:** `220ms cubic-bezier(0.22, 1, 0.36, 1)` cross-fade + `translateY(8px)` entry.
3. **Staggered Reveals:** KPI & issue cards stagger at `35ms` intervals via CSS custom property `--stagger-i` using `transform` + `opacity` only.
4. **Reduced Motion:** `@media (prefers-reduced-motion: reduce)` disables all transitions and keyframe animations immediately.
5. **DOM Virtualization Cap:** Data preview and audit tables render fast HTML fragments capped at 200 visible rows by default with a 1-click `"Show all"` toggle to prevent layout thrashing on large CSVs.

---

## 4. Anti-Patterns & Pre-Delivery Checklist
- No raw emojis used as UI/navigation icons (crisp inline Lucide-style SVGs only).
- No nested card bloat inside cards where clean dividers or subtle surface shifts suffice.
- No fake placeholder metrics — every KPI, chart bar, donut score, and sample button reflects real backend `CleanCsvResponse` data.
- `cursor: pointer` on all interactive buttons, tabs, and rows; visible `:focus-visible` emerald outline rings on keyboard navigation.
- Strict HTML escaping (`escapeHtml`) on every CSV header and cell rendered into the DOM.
