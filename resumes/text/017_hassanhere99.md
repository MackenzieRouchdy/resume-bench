# Muhammad Hassan

Software Engineer | SaaS Backends, LLM Agents and Evals | muhammad.hassan.99.cs@gmail.com | [LinkedIn](https://linkedin.com/in/hassanhere) | [GitHub](https://github.com/hassanhere99) | [muhammad-hassan-dev.vercel.app](https://muhammad-hassan-dev.vercel.app)

## Summary

Software engineer with 6 years of experience building SaaS backends and LLM-powered products across workforce management, fintech and health tech. Most recently at ReadyOn AI, built an LLM scheduling assistant used by hundreds of managers at MGM, Aramark and Hilton, and the feedback loop behind it: thumbs-down responses reviewed in Langfuse and turned into promptfoo eval cases run in CI. Joined as Senior (L5) and was promoted to Staff (L6). Before that, founding engineer at a fintech startup, leading 3-5 engineers. Core stack: TypeScript, Node.js/NestJS, Python/Django, React, PostgreSQL, AWS.

## Technical Skills

- **Languages:** TypeScript, JavaScript, Python
- **Backend:** Node.js, NestJS, Express, Django, GraphQL (Federation), REST, TypeORM, Celery, WebSockets, RabbitMQ, AWS SQS
- **Frontend:** React, Next.js, Redux, Zustand, React Query, Apollo Client, Tailwind CSS, PWA, IndexedDB
- **AI / LLM:** LLM agents and tool design, promptfoo evals, eval datasets, model benchmarking, Langfuse, RAG, vector search (Pinecone), Claude / GPT / Mistral APIs
- **Agent Tooling:** Claude Code skills, rules and plugins; MCP integrations (Jira, Langfuse, PostgreSQL, SigNoz); SigNoz
- **Databases:** PostgreSQL (read replicas, indexing, materialized views), PostGIS, MySQL, MongoDB, Redis
- **Cloud / DevOps:** AWS (EC2, RDS, S3, ECS Fargate, ECR, SQS, CloudWatch, Bedrock), GCP, Docker, Nginx, CI/CD Pipelines, GitHub Actions, Git, Linux, production on-call
- **Architecture / Other:** Distributed systems, multi-tenant SaaS, microservices, event-driven, TDD (Jest, pytest), JMeter, Stripe billing

## Experience

### Staff Software Engineer (L6) — ReadyOn AI (B2B Workforce Management SaaS) (May 2026 - Nov 2026)

Joined as Senior Software Engineer (L5); promoted to Staff (L6)

- Proposed and shipped an LLM scheduling assistant used by hundreds of managers at MGM, Aramark and Hilton, adding agent tools for time-off, eligibility and attendance on GraphQL resolvers; customers reported spending 60% less time on manual forms
- Built the feedback-to-eval loop end to end: thumbs-down responses reviewed in Langfuse, a Claude skill to confirm real bugs by instance ID, and each confirmed failure turned into a promptfoo eval case
- Built promptfoo eval suites with multi-tool chaining and smoke-tier CI guards, and used them to fix wrong date resolution, ambiguous shift references and leaked internal IDs
- Cut token usage by ~60% per flow in v2 by moving tools out of a long system prompt into Claude skills loaded on demand, measured by replaying the same flows on v1 and v2; launched v2
- Compared LLMs on cost and quality for the assistant; built the full Next.js chat UI with feedback buttons and live status via Pusher
- Built intra-shift rotations end to end in the shift-management service (NestJS, GraphQL Federation, PostgreSQL)
- Moved 20+ high-traffic schedule queries to PostgreSQL read replicas across 5 rollouts to take read load off the primary database
- Built the first per-feature SigNoz latency dashboard (p50, p95, p99), which surfaced 2 slow queries fixed with indexes
- Fixed security issues including PII exposed to worker apps, tenant ID enumeration, OTP consumed before validation and resolvers missing scope checks; rotated through production on-call

### Founding Engineer — Circler Inc. (AI-Powered Fintech SaaS, US-based, Remote) (Mar 2025 - May 2026)

- Built an AI bookkeeping platform pulling banking, accounting and marketplace data into LLM workflows, serving 20+ companies at 99.9% uptime
- Led a team of 3-5 engineers: architecture decisions, code reviews, sprint planning and zero-downtime deployments; owned the whole backend and ran client meetings
- Built an AI reconciliation agent on GPT and Claude APIs that cut reconciliation time by 50% at 1,000+ transactions a day
- Built VESPER, a Slack agent on Claude Opus (AWS Bedrock) with GitHub and log access that opens Jira tickets via Jira MCP, raises PRs for small changes and answers product/QA questions from knowledge-base skills
- Built RAG transaction categorization on QuickBooks history (Pinecone) with an auto-learning feedback loop; accuracy rose from ~60% to 87% in 2 months
- Built a vector search pipeline categorizing 500K-row, 1GB CSVs within 5 minutes; cut API response times ~35%
- Migrated the production database from GCP to AWS next to the backend, eliminating a ~$200/month data transfer bill, and cut ~$150/month in staging costs
- Integrated Stripe for monthly and annual plans plus usage-based metered billing

### Senior Software Engineer — Red Buffer, Islamabad (Dec 2020 - Feb 2025)

- Built a multi-tenant NestJS API platform test-first (99% Jest coverage) with token generation, RBAC, scoped permissions, rate limiting and usage monitoring
- Built the distributed backend of a national-scale health tracking platform: 4-6 stateless API instances published pings to RabbitMQ and 4-6 consumers wrote them to PostGIS, with a dead-letter queue so no ping was lost; load-tested with JMeter at ~10k requests/sec
- Designed materialized-view reporting pipelines that cut analytics query time by ~80%
- Compressed multi-GB geospatial polygon datasets to 7-9MB for real-time maps on low-bandwidth connections
- Reduced P95 query latency by 60%+ through indexing, query refactoring and connection pooling
- Built live sports commentary (RabbitMQ to WebSockets) serving 5,000 concurrent users; deployed it as containers on AWS ECS Fargate with ECR
- Built PES Spills, an offline-first PWA for hazard incident management with IndexedDB sync, conflict handling and role-based access; owned architecture and deployment as primary engineer

### Software Engineer, Backend (Part-Time) — YouScale LLC / iClosed (US-based SaaS) (Feb 2023 - Nov 2023)

- Built a scheduling engine with email/SMS reminder pipelines that reduced no-show rates by 25%
- Built cron-based event pipelines processing 10K+ scheduled events a month; maintained 99.5%+ uptime on Node.js services

### Associate Software Engineer — i2c Inc., Lahore (Sep 2020 - Dec 2020)

- Wrote a Python script that automated checks the team had been doing by hand on calculation data in CSV files

### Junior MERN Developer — Click Matrix (Pvt) Ltd, Lahore (Feb 2020 - Sep 2020)

- Built 5+ responsive React interfaces and REST APIs (Node.js, Express, MongoDB) on 2-week sprints; took part in code reviews
- Improved frontend performance and API efficiency through better data fetching and component design

## Projects

### Langfuse Trace Triage

[github.com/hassanhere99/langfuse-trace-triage](https://github.com/hassanhere99/langfuse-trace-triage)

- Open-source Claude Code skill that classifies LLM agent failures from Langfuse traces, suggests a fix and writes a promptfoo test. Tested fix placement over 108 runs on llama3.2:3b and published the results, misses included, on DEV Community (Nov 2026). 201 pytest tests, GitHub Actions CI.

### Navigators Club website

[navigators.travel](https://navigators.travel)

- Built a Pakistan tour operator's site in one month with Next.js, Payload CMS and MongoDB; enquiries are saved to an admin portal and emailed to the owner.

## Education

### BS Computer & Information Sciences — Pakistan Institute of Engineering and Applied Sciences (PIEAS) (2016 - 2020)

CGPA: 3.47 / 4.0
