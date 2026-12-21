# Soma Chénard-Koné

Montréal, QC · **(438) 889-9128**
[chenardkone@gmail.com](mailto:chenardkone@gmail.com) · [github.com/soma-ck](https://github.com/soma-ck) · [LinkedIn](https://www.linkedin.com/in/soma-chenardkone)

Backend and infrastructure developer, Montréal. I make systems that move data and hold up.

> Single-source-of-truth master résumé. Keep this comprehensive; export trimmed,
> role-tailored versions from it per application.

---

## Experience

### Mapek · Software Developer (Consultant)
*Jan 2026 - Present · .NET · Angular · Go · Python · Azure · PostgreSQL · AI agents*

Financial-services and AI software consultancy. Designed, built, and modernized
production systems across client engagements.

**ForzaNet · Financial trade management** · *.NET 10, Angular 18, EF Core, Hangfire, Clean Architecture/CQRS*
- Migrated four end-of-day financial reports from SQL Server Reporting Services to a server-side C# + Playwright HTML-to-PDF pipeline, retiring the SSRS dependency while preserving report fidelity.
- Executed a full SQL Server to PostgreSQL migration via an EF Core provider swap: converted T-SQL stored procedures to PL/pgSQL and built a data-migration tool that normalized datetime semantics and reseeded identity sequences across dozens of tables.
- Built a rules-based email-ingestion service (Microsoft Graph app-only auth, Hangfire cron) that regex-matches Bloomberg / counterparty mail and routes attachments to SFTP, data-upload, and ratings sinks with full audit logging.
- Implemented time-bounded (SCD2) Bloomberg ratings ingestion that diffs incoming XLSX against open rows and persists only changes; secured SFTP/GPG credentials at rest with AES-256-GCM EF value converters.

**MapekSRE · Autonomous SRE remediation** · *Python, FastAPI, Claude Agent SDK, React 19, PostgreSQL*
- Built an autonomous incident-remediation system on a MAPE-K loop that ingests Datadog/Sentry webhooks and uses the Claude Agent SDK to investigate production failures and open fix pull requests, cutting manual MTTR.
- Built a FastAPI backend (async SQLAlchemy, Alembic) on a durable PostgreSQL job queue that runs concurrent investigations in isolated git worktrees.
- Developed a GitHub App integration (JWT installation tokens, per-run and daily spend budgets, run timeouts) and a React 19 SPA streaming live agent output over Server-Sent Events.
- Implemented webhook deduplication (fingerprinting, occurrence thresholds, cooldowns) to prevent duplicate remediation attempts.

### Cybereco · Software Developer
*Jul 2025 - Present · BlocEASM, Enterprise Vulnerability Management · Go, Next.js, Azure, Terraform*
- Architected multi-environment Azure infrastructure with Terraform and a CI/CD pipeline enabling zero-downtime deployments of 6+ microservices.
- Developed a real-time vulnerability statistics platform with PostgreSQL materialized views, cutting dashboard load times by 90%.
- Redesigned the frontend in Next.js with virtualized tables handling 100,000+ assets and live dashboards.
- Implemented a microservices architecture with a jobs scheduler (Redis/Asynq), API services, and RabbitMQ messaging.

### Libre Média · Lead Software Developer
*Dec 2022 - Present · LibreMedia, AI content platform · Laravel, Python, Vue.js*
- Architected an audio-generation system on the ElevenLabs API with background queue processing and caching for 10k+ character content.
- Built a complete Stripe subscription platform with billing, credit tracking, and API-quota management.
- Shipped a PWA with cross-platform push notifications (iOS, macOS, Android) and offline support.
- Optimized infrastructure with Docker automation, queue processing, and WebP image optimization.

### Freelance · Software Solution Consultant
*Nov 2022 - Present · Client web development · PHP, JavaScript, MySQL*
- Built and maintained production websites for multiple clients with a focus on performance and scalability.
- Advised on architecture decisions and ran code-quality reviews.
- Implemented backend APIs and administered Linux server infrastructure.

---

## Selected Projects

### Beacon · Self-hosted dynamic DNS
*TypeScript, Express, Docker · [github.com/soma-ck/beacon](https://github.com/soma-ck/beacon)*
- Built a self-hosted dynamic DNS service in TypeScript/Express that keeps Cloudflare DNS records pointed at the current IP, with a configurable check interval and update history.
- Designed a clean, Notion-inspired web UI showing live status, obfuscated IPs, and recent updates, with built-in rate limiting.
- Set up multi-architecture (amd64/arm64) Docker builds via GitHub Actions, publishing images to GitHub Container Registry with build caching.
- Packaged for one-command self-hosting through Docker Compose and Portainer.

### Rubik's Cube Computer Vision System
*C++20, OpenCV · Computer vision team lead · IEEE Concordia*
- Designed a dual-camera system for real-time cube-state detection at sub-100ms, using O(1) 3D HSV lookup tables.
- Solved the HSV color-space wraparound problem with a dual-range calibration system spanning hue boundaries (0-10° and 170-179°).
- Built a cross-platform build system and camera abstraction with V4L2 for Linux/Windows.
- Parallelized dual-camera capture with std::thread and integrated the automatic solving algorithm.

---

## Skills

- **Languages:** C++ (20/23), C#, Go, Python, PHP, JS/TS, SQL
- **Frontend:** React, Next.js, Angular, Vue.js
- **Backend:** ASP.NET Core, Laravel, FastAPI, Node.js, REST, GraphQL, Redis, RabbitMQ, Asynq
- **Architecture:** Clean Architecture, CQRS/MediatR, Microservices, Event-Driven, Hangfire
- **Data:** PostgreSQL, SQL Server, MySQL, MariaDB, EF Core, GORM, Materialized Views, SCD2/ETL
- **AI:** Claude Agent SDK, autonomous agents (MAPE-K), LLM tool integration
- **Cloud / DevOps:** Azure (Container Apps, Key Vault, Blob), Terraform, Docker, Kubernetes, Podman, Proxmox, GitHub Actions, CI/CD
- **Integrations:** Microsoft Graph, SFTP/FTP, GPG/AES, Stripe, QuickBooks, Bloomberg, Cloudflare, Playwright
- **CV / Robotics:** OpenCV, V4L2, real-time systems, color-space processing, camera calibration, CAD
- **Tooling:** Git, Linux administration, reverse engineering (IDA Pro, Ghidra)

---

## Languages
French (native) · English (fluent) · perfectly bilingual

## Education
**Concordia University** · B.Eng. Computer Engineering · expected 2029
