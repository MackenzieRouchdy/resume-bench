# Priyansh Jha

**Software Engineer — Full-Stack / Backend**

Jaipur, India (IST) | Open to remote | +91 74897 25428 | priyanshjhaa17@gmail.com | [priyanshhjha.me](https://priyanshhjha.me) | [github.com/priyanshjhaa](https://github.com/priyanshjhaa) | [linkedin.com/in/priyansh-jha-489966284](https://linkedin.com/in/priyansh-jha-489966284)

## Summary

Final-year Computer Science student (graduating June 2027) who builds web products end to end: Next.js and React frontends, TypeScript (NestJS) and Go APIs, PostgreSQL data models, Redis/BullMQ workers and Docker-based releases. Built an approval-gated LLM agent, a change-impact analysis tool and a Go deployment API, each with automated tests. Seeking junior or graduate full-stack, backend or AI application engineering roles, remote; open to internships now and full-time from June 2027.

## Technical Skills

- **Languages:** TypeScript, JavaScript, Go, SQL, Python
- **Frontend:** React, Next.js (App Router), Tailwind CSS, TanStack Query
- **Backend:** Node.js, NestJS, Express, Go (pgx, sqlc), REST APIs, OpenAPI, OAuth, GitHub Apps, webhooks, Server-Sent Events
- **Data:** PostgreSQL, pgvector, Redis, BullMQ, Drizzle ORM, Prisma, Supabase
- **AI:** LLM APIs (Groq, OpenRouter, OpenAI), retrieval (RAG), embeddings, tool calling, streaming, prompt-injection defenses
- **Tools:** Docker, Docker Compose, Git, GitHub Actions, Linux, Vercel, Clerk, Better Auth

## Projects

### Execute — AI agent for business workflows

[github.com/priyanshjhaa/Execute](https://github.com/priyanshjhaa/Execute)

Next.js, TypeScript, PostgreSQL (Supabase), Drizzle ORM, Groq / OpenRouter, Resend

- Built an LLM agent that turns plain-English requests into workflow proposals; every change it makes is saved as an expiring proposal and runs through a deterministic executor only after the user approves it.
- Made approvals safe to retry with tenant-scoped tools, idempotent approve/reject handling, and stale-state checks that revalidate a workflow before applying an update.
- Added streaming with cancellation, bounded context with rolling summaries, per-call token and latency tracking, daily usage limits, provider fallback, and a scheduled monitor that classifies failed runs.
- Wrote regression tests for tenant isolation, prompt injection, approvals and provider outages; released behind feature flags.

### Atlas — Change-impact analysis for engineering teams

[github.com/priyanshjhaa/Atlas](https://github.com/priyanshjhaa/Atlas)

Next.js, NestJS, TypeScript, PostgreSQL + pgvector, Redis, BullMQ, Better Auth, Docker

- Built GitHub App and Notion OAuth ingestion that incrementally syncs repositories, commits, PRs, reviews and documents into a cross-repository code and dependency graph, with sign-in kept separate from scoped repository access.
- Generates persisted impact reports for a planned change or PR that cite source evidence, with risks, unknowns and a verification plan; LLM context is bounded, filtered for prompt injection and guarded by provider timeouts.
- Moved sync into BullMQ workers with separate web, API, worker and migration Docker images; the release gate runs typecheck, lint, unit, end-to-end and container tests including backup/restore.

### Sprout — Deployment platform for small apps (in development)

[github.com/priyanshjhaa/Sprout](https://github.com/priyanshjhaa/Sprout)

Go, pgx, sqlc, PostgreSQL, Drizzle ORM, Next.js, TanStack Query, Clerk, Docker

- Building a Go API that verifies Clerk sessions, maps them to local users and enforces workspace membership and per-app roles, with typed sqlc queries and an OpenAPI contract.
- Designed a 13-table PostgreSQL schema whose constraints enforce product rules: one active build per app, simulated deployments never marked live, invitation tokens stored only as SHA-256 digests.
- Built uploaded Node.js apps in sealed Docker containers and streamed deployment progress over SSE with cancellation.

### CodeMap — Chat with a codebase

[github.com/priyanshjhaa/CodeMap](https://github.com/priyanshjhaa/CodeMap)

Next.js, NestJS, Prisma, PostgreSQL + pgvector, Redis, BullMQ

- Indexes a GitHub repository in a BullMQ worker (manual or push-webhook triggered, cancellable, skipping unchanged files by checksum) and answers questions with cited code retrieved through pgvector.

## Education

### B.Tech, Computer Science and Engineering — Manipal University Jaipur (2023 – June 2027 (expected))
