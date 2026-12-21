# Osmar Alejandro Betancourt Avello

**Tech Leader & End-to-End AI Platform Engineer (Full Stack · Cloud · DevSecOps · MCPs / AI Agents)**

[oaba.dev@gmail.com](mailto:oaba.dev@gmail.com) | +584121817101 | <https://www.betancourtosmar.com> | Caracas, Distrito Capital, VE

- **GitHub**: [osmarbetancourt](https://github.com/osmarbetancourt)
- **LinkedIn**: [BetancourtOsmar](https://www.linkedin.com/in/BetancourtOsmar)

## Summary

End-to-end AI platform engineer and software-agency founder with 5+ years of experience. Architects and ships production systems across the whole stack: self-hosted Kubernetes handling millions of requests/day, multi-service backends (Django, Rust, Node), native iOS/Android apps, and AI-agent/LLM integrations (OpenAI, Anthropic, Gemini, MCP), owning delivery from architecture through cloud/IaC, CI/CD, observability, and DevSecOps.

## Experience

### Founder & Principal Engineer — DreamIT Software (2026-01 – Present)

End-to-end software consultancy & development agency ('if you can dream it, we can build it'). Delivers full platforms for clients from architecture and cloud infrastructure to backend, frontend, native mobile, and operations.

- Founded an end-to-end software agency delivering full platforms for clients: architecture, cloud infrastructure, backend, frontend, native mobile, and ongoing operations.
- Architected and shipped production systems across a wide stack: high-traffic platforms on self-hosted Kubernetes, multi-service backends (Django, Rust/Axum, Node), and native iOS/Android apps.
- Own the full delivery lifecycle: cloud/IaC (AWS CloudFormation, OpenTofu), CI/CD, observability (Prometheus/Grafana/Loki), and DevSecOps, while acting as the direct technical contact for clients.

### Tech Leader & End-to-End AI Platform Engineer — Moneybook (2025-08 – 2026-01)

- Designed and implemented the full AWS architecture and DevOps strategy for a virtual AI assistant platform focused on bank debt collection.
- Developed the entire backend in Django, containerized with Docker and Kubernetes for scalable deployments.
- Engineered a custom AI agent using the OpenAI Agents SDK and Model Context Protocol (MCP).

### IT Technical Leader & Senior Jira Analyst — Solutions for Everyone (S4E) (2024-03 – 2025-08)

- Led technical projects and teams, software validation, and AI solution design (Jira / customer chatbots).
- Delivered full-stack software solutions and deployed AI agents within cloud environments.
- Main technical representative in customer meetings; mentored and trained new team members.

### Jira Analyst & AWS Cloud Practitioner — Solutions for Everyone (S4E) (2021-06 – 2024-03)

- Coordinated technical projects using agile methodologies (Kanban, Scrum).
- Automated software creation processes, reducing delivery time from 30 hours to 2 hours.
- Managed successful Jira and AWS integrations across cross-functional teams.

## Skills

- **AI / ML & Agents**: OpenAI SDK, OpenAI Agents SDK, Anthropic Claude API, Google Gemini, Google Vertex AI, Model Context Protocol (MCP), Custom MCP Servers, LoRA, PEFT, Hugging Face, Advanced Hybrid RAG, Pinecone, FAISS, pgvector, sentence-transformers, Google MediaPipe, Apple Vision, Google STT/TTS, Splink, statsmodels, PyTorch, Pandas
- **Backend & Languages**: Python, Django, adrf (async DRF), FastAPI, Rust, Axum, Tokio, SeaORM, Node.js, Express 5, C#, Celery, BullMQ, arq, SQLAlchemy, Drizzle ORM, Prisma, Pydantic, Zod, OAuth 2.1 + PKCE, JWT, Stripe, WhatsApp Cloud API, Playwright, Selenium
- **Frontend**: React, Next.js, TypeScript, JavaScript, Vite, TanStack Query, Zustand, Redux Toolkit, Tailwind CSS, shadcn/ui, Radix UI, Framer Motion, GSAP, three.js, MapLibre GL, Leaflet, Recharts, Monaco Editor, next-intl, Unity 3D
- **Native Mobile**: Swift, SwiftUI, WidgetKit, HealthKit, watchOS, WeatherKit, Apple Intelligence (FoundationModels), Kotlin, Jetpack Compose, React Native, Expo
- **Databases**: PostgreSQL, pgvector, PgBouncer, MySQL, MongoDB, Snowflake, BigQuery, ClickHouse, DuckDB, Valkey, Redis
- **DevOps, Cloud & Self-Hosted Infra**: Docker, Docker Compose, Kubernetes, K3s, AWS, AWS CloudFormation, GCP, Hetzner, Render, Cloudflare (Workers/R2/Pages/Turnstile), Terraform, OpenTofu, Caddy, Nginx, HAProxy, GitHub Actions, GHCR, Prometheus, Grafana, Loki, CodeQL, Semgrep, Gitleaks, OWASP ZAP, Mailu (self-hosted mail), Vaultwarden, Outline

## Projects

### High-Traffic Real-Time Emergency-Response Platform (self-hosted Kubernetes)

Architected and operated a public crisis-mapping platform sustaining ~3M requests/day (measured in Cloudflare) with zero downtime. Provisioned a k3s cluster as code with OpenTofu; tuned HPA (API pods 3→30) plus cluster-autoscaler for emergency spikes; shielded Postgres with PgBouncer and a Cloudflare+Valkey caching/rate-limit edge; ran Prometheus/Grafana/Loki observability and a DevSecOps CI pipeline.

### Multi-Domain Work-Management & Analytics Platform

ClickUp/Jira-class internal platform spanning 32 domain services (billing, capacity, boards, HR, automation, ingestion, analytics, permissions, Jira/GitHub integrations). Deployed on AWS defined entirely in CloudFormation: EC2 ASG behind ALB, RDS Postgres with streaming read-replica, ElastiCache, S3, CloudFront.

### Native iOS App: On-Device Computer Vision & Real-Time Voice

Native SwiftUI app (iOS 18) performing on-device face-landmark analysis with Apple Vision + AVFoundation (no server round-trip). Real-time SSE event stream, live voice assistant, Siri App Intent, notification-service extension; XcodeGen project.

### Multi-Tenant Analytics SaaS in Rust

Type-safe async analytics backend in Rust (Axum, SeaORM, Tokio, sqlx) with OpenAPI docs, Docker/Caddy CI. Sibling financial build adds a daily prod→local data-sync with read-only schema isolation for safe analytics on production data.

### Native Android app · pgvector multi-worker backend · MCP servers

Native Android (Kotlin/Jetpack Compose) companion app; a pgvector + multi-worker (BullMQ) Node backend with self-hosted Prometheus/Loki/Grafana; and custom MCP servers (Jira/Render/Outline/GitHub) with hand-rolled OAuth 2.1 + PKCE.

### Self-hosted infrastructure

Owns the full stack down to DNS and mail: self-hosted Mailu mail server (Postfix/Dovecot/Rspamd/Unbound), HashiCorp Vault / Vaultwarden, and Outline wiki, fronted by Caddy with a Prometheus/Grafana/Loki observability stack.

## Certificates

- Hugging Face: Large Language Models (LLM) Course — Hugging Face
- Hugging Face: Model Context Protocol (MCP) Course — Hugging Face
- Hugging Face: Agents Course — Hugging Face
- Associate AI Engineer for Developers — DataCamp
- Professional Data Engineer in Python — DataCamp
- Developing Large Language Models — DataCamp
- Managing Jira Projects (Data Center & Cloud) — Atlassian
