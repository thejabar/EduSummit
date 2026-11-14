# EduSummit — Development Plan: From Curated List to Most Advanced Academic AI Platform

**Location:** `D:\EduSummit` (strict)  
**Developer:** MavenDev  
**License:** MIT  
**Current state:** Static curated list (7 categories, 21 projects, Markdown only)  
**Target state:** Most advanced academic AI workflow platform in its category

---

## 1. Vision

Transform EduSummit from a static directory of links into an **intelligent, interactive, production-grade platform** that helps researchers, students, and lab builders discover, evaluate, connect, and orchestrate academic AI tools — with live MCP integrations, a downloadable skill marketplace, workflow composition, AI-powered recommendations, and full tool lifecycle tracking.

**"Most advanced in its category" means:**
- Not just a list — a *live registry* with verified tool status
- Not just links — *connectable* MCP servers and skill packs you can install with one click
- Not just discovery — *workflow orchestration* (discover → read → synthesize → write → automate)
- Not just passive reading — AI-assisted evaluation, comparison, and onboarding of tools
- Community-driven but professionally maintained (CI-validated links, moderation, analytics)

---

## 2. Current State Assessment (baseline at D:\EduSummit)

| Asset | Status | Notes |
|-------|--------|-------|
| `README.md` / `README.zh-CN.md` | English + Simplified Chinese | Good bilingual base |
| `CONTRIBUTING.md` | Entry format defined | Needs contribution tooling |
| `LICENSE` | MIT (MavenDev) | Clear |
| `categories/` | 7 category `.md` files | Static, no metadata structure |
| Backend / frontend | None | Pure static files |
| Database | None | Links only |
| Authentication | None | Public read-only |
| API | None | No programmatic access |
| MCP integration | Listed only | Not connected |
| CI/CD | None | Manual edits only |

**Gap to "most advanced":** Everything from data structure to user experience to actual tool connectivity is missing.

---

## 3. Target Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT LAYER                              │
│  Next.js (React) web app  ·  PWA  ·  Browser extension     │
│  VS Code / Claude Code extension  ·  CLI (edu-summit)      │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    API GATEWAY                               │
│  FastAPI / Node.js  ·  REST + GraphQL  ·  Webhooks          │
│  Auth (OAuth2 + JWT)  ·  Rate limiting  ·  Public API keys  │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    CORE SERVICES                             │
│  Tool Registry  ·  Skill Marketplace  ·  MCP Adapter Pool   │
│  Workflow Composer  ·  Recommendation Engine  ·  Link Monitor│
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    DATA LAYER                                │
│  PostgreSQL (tools, users, skills, ratings, audits)         │
│  Redis (caching, sessions, rate limiting)                   │
│  Object storage (skill packs, logos, screenshots)           │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    INTEGRATION LAYER                          │
│  Live MCP servers (arXiv, Zotero, paper-search, etc.)       │
│  GitHub webhooks (contributions)                            │
│  Third-party academic APIs (OpenAlex, Semantic Scholar, etc)│
└─────────────────────────────────────────────────────────────┘
```

---

## 4. Phased Roadmap (20 Weeks)

### Phase 1 — Foundation & Infrastructure (Weeks 1–4)
**Goal:** Turn the static repo into a versioned, testable, deployable codebase with a data model and API.

**Deliverables:**
- Git repository initialized at `D:\EduSummit` with `main` branch
- `backend/` — FastAPI service with SQLAlchemy + Alembic migrations
- `frontend/` — Next.js 14+ (App Router), TypeScript, Tailwind CSS
- `database/` — PostgreSQL schema: `tools`, `categories`, `skills`, `mcp_servers`, `users`, `favorites`, `ratings`, `link_audits`
- Docker + `docker-compose.yml` for local dev
- GitHub Actions CI: lint, type-check, test, build
- Seed data: import all 21 existing tools + 7 categories from Markdown into DB
- Basic REST API: `GET /api/tools`, `GET /api/categories`, `GET /api/skills`
- Health-check endpoint and link-status monitoring (HTTP 200/404 for each repo)

**Success criteria:**
- `docker compose up` runs full stack locally
- All 21 existing tools importable as DB records with metadata
- API returns JSON where README previously returned Markdown

---

### Phase 2 — Core Platform & User Experience (Weeks 5–8)
**Goal:** Make EduSummit interactive — search, compare, save, and rate tools.

**Deliverables:**
- Advanced search: full-text search on name, description, tags, category
- Filtering: by category, tags (`MCP`, `PDF`, `RAG`, `Local`, `Agent`, `Writing`, etc.), maintenance status, license
- Tool detail pages: rich metadata (stars, forks, last commit, open issues, README summary, installation command, MCP capability)
- Comparison tool: side-by-side comparison of 2–4 tools
- User accounts: registration, login, OAuth2 (GitHub/Google), JWT
- Favorites / collections: users can create named collections (e.g., "My Lit Review Stack")
- Ratings & reviews: 1–5 stars + text review per tool
- "Install guide" generator: copy-paste setup commands per tool
- Responsive UI: dark mode, mobile-first, bilingual (EN/ZH-CN) i18n

**Success criteria:**
- User can sign up, save a tool to a collection, and rate it
- Search returns results in <200ms
- Detail page auto-fetches GitHub metadata (stars, last push)

---

### Phase 3 — Live MCP & Skill Integration (Weeks 9–12)
**Goal:** Make EduSummit *connectable* — not just a list of links, but a gateway to the tools themselves.

**Deliverables:**
- **MCP Adapter Pool:** EduSummit hosts/ proxies connections to listed MCP servers (arXiv, Zotero, paper-search, Research-MCP). Users can connect their assistant to EduSummit as a single MCP endpoint that fans out to academic tools.
- **Skill Marketplace:** downloadable skill packs (JSON/YAML prompt bundles) from `claude-scientific-skills`, `AI-research-SKILLs`, `agent-research-skills`, etc. One-click "Add to Claude Code" / "Add to Assistant."
- **Tool status badges:** live CI check — is the GitHub repo active? Is the MCP server reachable? Badge on each tool card (`Active`, `Stale`, `Unverified`).
- **RAG over the directory:** vector index (pgvector or Chroma) over all tool descriptions; semantic search ("find tools for reading PDFs with OCR").
- **AI onboarding assistant:** chat interface that recommends a starter path (Lit Review, Reading & Synthesis, Writing, Advanced Agent) based on user goals.

**Success criteria:**
- User connects Claude/Claude Code to EduSummit MCP endpoint
- User installs a skill pack from the marketplace into Claude Code
- Semantic search outperforms keyword search in relevance testing

---

### Phase 4 — Workflow Composer (Weeks 13–16)
**Goal:** Orchestrate multi-tool academic workflows visually.

**Deliverables:**
- **Workflow Composer:** drag-and-drop DAG builder for academic pipelines:
  - Example: `arXiv Search → MinerU PDF Parse → paper-qa Q&A → claude-scientific-writer Draft → Zotero Save`
- Node library: each EduSummit tool becomes a composable node with inputs/outputs
- Workflow templates: pre-built starter paths from the README (Lit Review Starter, Reading Stack, Writing Workflow, Advanced Agent)
- Execute workflows: trigger via API, view execution logs, export results (Markdown, PDF, BibTeX)
- Share workflows: public URL, fork/clone other users' workflows
- Version history for workflows

**Success criteria:**
- User builds and runs a 4-node paper-reading workflow end-to-end
- Workflow export produces a runnable `.json` or `.yaml` definition

---

### Phase 5 — Ecosystem, CLI & Extensions (Weeks 17–18)
**Goal:** Reach users where they work (terminal, editor, browser).

**Deliverables:**
- **CLI tool (`edu-summit`):** Python package installable via pip
  - `edu-summit search "pdf extraction"`
  - `edu-summit install skill claude-scientific-skills`
  - `edu-summit mcp connect zotero`
  - `edu-summit workflow run my-lit-review.yaml`
- **Browser extension:** highlight a paper title on any site → search EduSummit for related tools
- **VS Code / Claude Code extension:** open EduSummit tool details inside the editor; insert citations; run skills
- **Public API + API keys:** third-party developers can build on EduSummit registry
- **Webhooks:** notify users when a tracked tool releases an update or goes stale

**Success criteria:**
- CLI installed and functional on Windows/macOS/Linux
- Extension published to VS Code Marketplace (or at least local .vsix installable)

---

### Phase 6 — Community, Moderation & Scale (Weeks 19–20)
**Goal:** Make EduSummit self-sustaining and trustworthy.

**Deliverables:**
- Contribution portal: web form to submit new tools; auto-validates GitHub URL, creates a PR to `categories/`
- Moderation queue: maintainers review submissions, flag abandoned repos
- Maintainer dashboard: tool health stats, broken-link reports, top contributors
- Analytics: tool popularity, search trends, workflow execution counts (opt-in, privacy-first)
- Expanded i18n: add more languages beyond EN/ZH-CN
- Enterprise/team features: shared collections, SSO (optional)
- Documentation site: `/docs` with contributor guide, API reference, self-hosting instructions

**Success criteria:**
- External contributor can submit a tool via web form and see it reviewed
- <1% broken links across the registry (weekly audit)

---

## 5. Technical Stack Recommendations

| Layer | Technology | Reason |
|-------|-----------|--------|
| Frontend | Next.js 14+, TypeScript, Tailwind CSS, shadcn/ui | Fast, SEO-friendly, component-rich |
| Backend | FastAPI (Python) | Async, automatic OpenAPI docs, strong typing |
| Database | PostgreSQL + pgvector | Relational + semantic search |
| Cache/Queue | Redis | Sessions, rate limiting, background jobs |
| Auth | OAuth2 (GitHub, Google) + JWT | Industry standard |
| Container | Docker + docker-compose | Reproducible local dev |
| CI/CD | GitHub Actions | Test, lint, build, deploy |
| Vector search | pgvector (in Postgres) | Semantic search without new infra |
| MCP | Official MCP SDK (Python/TypeScript) | Connect to academic tools |
| Deployment | Dockerfly / Railway / Fly.io / self-hosted | Flexible hosting |

---

## 6. Data Model (Key Entities)

```
Tool: id, name, repo_url, description, category_id, tags[], stars, forks,
      last_commit_at, license, mcp_enabled, skill_packs[], status,
      install_guide, created_at, updated_at

Category: id, name, slug, description, tool_count, icon

Skill: id, name, tool_id, description, format (json/yaml), download_url,
       compatible_with[] (Claude, Claude Code, etc.), tags[], rating

MCPServer: id, name, endpoint_url, transport (stdio/http), tool_ids[],
           status, last_checked_at

User: id, email, username, password_hash, avatar, collections[], preferences

Collection: id, user_id, name, description, tools[], is_public, created_at

Rating: id, tool_id, user_id, score (1-5), review_text, created_at

LinkAudit: id, tool_id, url, status_code, checked_at, is_broken

Workflow: id, user_id, name, definition_json, nodes[], edges[],
          is_template, created_at, updated_at, run_count
```

---

## 7. Success Metrics / KPIs

| KPI | Target (Week 20) |
|-----|-----------------|
| Tools in registry | 50+ (from 21) |
| Skill packs downloadable | 20+ |
| MCP servers connected | 5+ |
| Monthly active users | 500+ |
| Search response time | <200ms (p95) |
| Link audit pass rate | >99% |
| Workflows created | 100+ |
| API keys issued | 20+ |
| Contributions merged | 10+ external |

---

## 8. Risks & Mitigation

| Risk | Mitigation |
|------|------------|
| Listed tools go abandoned | Weekly link audit; status badges (`Stale`, `Unverified`); community flagging |
| MCP server security | Sandboxed adapter pool; permission scopes; user reviews before connecting |
| Skill pack quality | Curated marketplace; maintainer approval; user ratings |
| Scope creep | Strict phase gates; MVP per phase; no new phase until previous KPIs met |
| Bilingual maintenance | i18n framework from day 1; all new strings in EN + ZH-CN |

---

## 9. Immediate Next Steps (Week 1 — Do This Now)

1. `cd D:\EduSummit`
2. `git init` and create `main` branch
3. Add `.gitignore` (Python, Node, `.env`, `dist/`, `build/`)
4. Create `backend/`, `frontend/`, `docker-compose.yml`, `README.development.md`
5. Write a Python script to parse `categories/*.md` and seed `tools` table
6. Stand up FastAPI with one endpoint: `GET /api/health`
7. Commit and push to a remote (GitHub/GitLab)

---

## 10. How to Use This Plan

- **Week 1–4:** Build foundation only. Do not start UI polish until API works.
- **Week 5–8:** Build the frontend around the API. Prioritize search and detail pages.
- **Week 9–12:** This is the differentiator phase — MCP and skills make EduSummit "advanced."
- **Week 13–16:** Workflow composer is the moat — no other academic list has this.
- **Week 17–20:** Ship CLI/extensions; open to contributors.

All code lives under `D:\EduSummit`. Do not develop outside this directory.
