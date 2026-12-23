# Akhilesh Rangani

[avi.mn](https://avi.mn) · [GitHub](https://github.com/akhileshrangani4) · [LinkedIn](https://linkedin.com/in/akhileshrangani) · San Francisco, CA

Full-stack engineer who builds **SDKs**, **CLIs**, **sandboxed app runtimes**, and **LLM agent pipelines** in **React** and **TypeScript**, across **MCP**, **streaming infrastructure**, **real-time systems**, and **RAG**.

## Experience

**Founding Engineer** (prev. Intern) | **[Charming](https://usecharming.com) (formerly [Tambo](https://tambo.co))** | Remote | Mar 2025 – Present

- **Built the Tambo CLI and component library**: device **auth**, **framework detection**, a non-interactive mode for **AI agents**, **streaming** prop rendering, and **tool execution**. Core contributor to an **open-source SDK** with **3,800+ users** and **11k+ stars**.
- Owned the **app runtime** at Charming: moved execution onto a **workerd** sandbox, wrote the **sandbox-escape** suite, and shipped a sealed **secret store** with **key rotation**, per-host **egress allowlists**, and **custom domains** with per-visitor isolation.
- Owned **connectors**, the top ask from weekly **user calls**: versioned per-route connector imports, **per-function permissions** bound to a code digest that resets on change, and **managed OAuth** across **121 services** and **11k+ tools**.
- Owned the **agent surface**: a **31-tool MCP server** with full **OAuth** (dynamic client registration, path-scoped resource metadata, cross-origin login proxy), refactored from **3,023 to 495 lines** behind an integration oracle, with a **CI** contract gate. Led a one-way **Better Auth** OAuth migration with a compatibility shim that kept **250 Claude clients** signed in.
- Rebuilt first-run onboarding from **session recordings** and user feedback, instrumented the funnel in **PostHog**, and took **signup-to-first-app conversion from 17% to 25%**, cutting median time to first app to under 20 minutes. Shipped **Stripe billing**.

**Research Assistant in AI** | **[George Washington University](https://gwdhi.org/student-spotlight-akhilesh-rangani/)** | Washington, DC | May 2024 – Dec 2025

- **Built Teach Anything from scratch**: **open-source RAG platform** where professors turn course materials into **AI chatbots**. Rebuilt v2 in **3.5 weeks**; grew to **380+ professors** in **25 countries** with **300+ chatbots**, featured in the **[New York Times](https://www.nytimes.com/2026/01/17/nyregion/ai-college-classes.html)**.
- Built the **ingestion pipeline** behind **4,300+ course files**: direct-to-storage uploads, **async processing** on Upstash QStash with retries and progress tracking, and **pgvector** semantic search with **streaming** answers on the **AI SDK** and **Redis** rate limiting.
- Designed the **multi-tenant architecture**: professor approval workflows, domain-based **access control**, **embeddable** chatbots for course sites, and **usage analytics** across **~7,000 conversations** and **51k messages**.

**Software Engineer** | **[GitWit](https://gitwit.dev)** | Remote | Apr 2024 – Dec 2025

- Core engineer on Sandbox, an **open-source cloud IDE** with an **AI copilot** on **E2B** sandboxes. Built **Monaco editor** integration, the file system, per-language run commands, **WebSocket** terminals, and **one-click deploys** via Dokku.
- **Built the AI copilot**: chat with **multi-file context**, an **Apply** button with **inline diffs**, and a multi-provider **streaming tool-calling** loop with per-user **API keys** sealed with **AES-256-GCM**.
- Re-architected the AI package into a **provider-agnostic** wrapper on AI SDK v6, moved its endpoints onto **Hono**, restructured the repo into a **Turborepo monorepo**, added **GitHub** integration, and set up CI with separate e2e tests.

**Co-Founder & CTO** | **Triclone Technologies** | Surat, India | Jul 2022 – May 2023

- **Built a field service CRM from the ground up**: **GraphQL** API on **Express.js** and **MongoDB** for job scheduling, dispatch, and live technician tracking, shipped cross-platform with **Next.js**, **Flutter**, and **Firebase** for real-time sync and push.
- Led a team of 5. Reduced **deployment time by 25%** with **CI/CD** pipelines, **Docker**, and auto-scaling on **AWS** and **Azure**, plus **Sentry** and **serverless** webhook processing.

## Projects

**[heel](https://useheel.dev)** – Intent-based access control for AI agents | *open source, in progress, 740 npm downloads/week*

- Gateway between agents and everything they touch (**MCP servers**, HTTP APIs, CLIs): holds the **credentials** and checks every call against **YAML rules on its real arguments** (who an email goes to, which repo, how many deletes this run). Rules decide, never a model. Risky calls wait for a **passkey** approval on the owner's phone.
- **Red-teamed** it with attacker agents and replayed real public agent incidents as **e2e tests**.

**[agent-peek](https://github.com/akhileshrangani4/agent-peek)** – Shared context feed for coding agents | open source, **500 npm downloads/week**

- **CLI, MCP server, and TypeScript library** giving local agents a typed, **token-budgeted** feed of findings, warnings, intents, and **handoffs**, each with its own TTL. A session out of context hands off state and next actions; the next agent reads a ranked cursor-based delta instead of re-exploring the repo. **8 read-only adapters** for different coding agents.

**[Teach Anything](https://github.com/akhileshrangani4/teachanything)** – Open-source course chatbots | *maintainer, 2024 – Present*

- Rebuilt retrieval as **agentic hybrid search** (vector, Postgres FTS, and trigram fused by **reciprocal rank fusion**) with page-level citations, cutting a chat turn from **two embeddings and two LLM round trips to one of each** and running the retrievers concurrently. Added a **crawler** with stuck-crawl recovery and multilingual **voice input** on Whisper.
- Shipped a **quiz engine** on the **AI SDK** transport that salvages token-truncated and text-leaked model output instead of failing, and a **vision** pass that reads scanned PDFs and diagrams.

**[The Agent Factory](https://charm.ing/avi/the-agent-factory-slides)** – GitHub-native agent pipeline | *Charming*

- Built a pipeline where a **GitHub issue becomes a merged PR with no human at the keyboard**: no orchestrator, because **GitHub is the runtime and the memory**. Stateless **headless Claude Code** jobs in **CI** read state from labels and reviews on wake and write it back on exit. **448 of 2,624 merged PRs fully agent-authored** over 22 weeks with 3 engineers.
- Added the circuit breakers that make it safe to leave running: a 3-attempt cap, size and path gates, and no self-editing of workflows.

**[The Standup App](https://github.com/tambo-labs/thestandupapp)** – AI-powered team dashboard

- **Multi-tenant** platform on **WorkOS auth** where plain-English questions return **interactive components** (PR lists, issue trackers, sprint views) built from **Linear** and **GitHub** data via Tambo's **generative UI SDK**.

## Tech Stack

**Languages:** TypeScript, JavaScript, Python, Java, Swift, SQL, C++, Dart, HTML, CSS
**Frameworks & Libraries:** React, Next.js, Node.js, Express, Vite, Svelte, Flutter, AI SDK, Zod, Clerk, Tailwind CSS
**Tools & Platforms:** Docker, Kubernetes, Turborepo, PostgreSQL, MongoDB, Redis, Prisma, Drizzle, workerd, E2B, Dokku, PostHog, AWS, Azure, GCP, Cloudflare, Vercel, Railway, Supabase
**Core:** SDK Design, CLI Tooling, MCP & OAuth, Agent Orchestration, Sandboxed Runtimes, Streaming, RAG

## Education

**MS Computer Science** | George Washington University | Graduated Dec 2025
