# Nathan Nelson

Software Engineer | [nathan@ratitack.dev](mailto:nathan@ratitack.dev) | @natitack | @nathanfnelson

## Education

### Computer Science, B.S. — Oregon State University - Cascades (Sep 2022 - Aug 2025)

- Cum Laude; VP of Hacker Refactor (ACM-W) Computer Science Club.
- Relevant Coursework: Computer Architecture & Assembly, Operating Systems, Discrete Math, Statistics for Engineers

### Computer Science, A.S. (transferred) — Foothill College, Los Altos Hills (Jan 2019 - Sep 2021)

- STEM Core Participant & Dean’s List Honoree; coursework in AWS, Data Structures & Algorithms, and Databases.

## Work Experience

### Software Engineer (Part-time) — Lexara, Remote (Dec 2025 - Jul 2026)

- Core engineer (1,000+ commits) on a Cloudflare legal-tech platform: firm console, AI intake chatbot, conflict checks.
- Built the Volunteer Lawyers Project program: poverty-line eligibility classifier, county-aware legal-aid referral routing (decision tree + RAG over R2), consent-gated sensitive fields, AI-written referral emails, and grant reporting.
- Hardened conflict detection on Cloudflare Workflows + Queues: Clio/PracticePanther contact matching with dedup and per-match provenance, plus OAuth token refresh with a distributed guard and AES-GCM-encrypted credentials.
- Built the GitHub Actions CI/CD with D1 schema-drift detection across 75+ migrations, the Playwright + Vitest suites, and a devcontainer meta-repo that bootstraps all ~10 service repos in one step.

### Google Cellular Operations Technician — Astreya, Mountain View (Oct 2017 - Feb 2018)

- Managed inventory and deployment of thousands of Google’s refurbished corporate cellular devices, overhauled weekly audit and documentation practices, and supported 100+ users weekly via tickets, chat, and walk-ins.

### Tech Support Analyst & EMR Trainer — Intermountain Healthcare, Salt Lake City (Jul 2015 - Jul 2017)

- Supported Intermountain’s 40,000 employees remotely, coordinated a three-person after-hours Incident Management team, and trained thirty physicians and nurse practitioners on the iCentra (Cerner) EMR.

## Projects

### prequel — open-source Workers template — Personal Project (Dec 2025 - Present)

- Open-sourced (MIT) core of build-it-2, my private platform (16 workers, 9 containerized services incl. a Go backend) running an AI chat app, a fitness dashboard, a workout-log API, self-hosted observability, and natitack.dev.
- Each product is declared once in a typed manifest that generates its auth realm, routing, deploy order, and CI wiring.
- Zero-trust: only SPA hosts are public; the gateway and backends use service bindings, signed tokens, and passkey auth.
- 40+ executable checks gate CI, plus an agent-first dev container on GHCR. build-it-2: 3,000+ commits, 2,100+ PRs.

### Github @natitack/build-it — Group Project (2025)

- Identifies permitted uses for properties within the Bend UGB

### Github @natitack/PaletteFlow — Capstone Project (2025)

- Web application to generate brand identities for websites

## Volunteer Experience

### Bend Planning Commissioner — Bend, Oregon (2024 - Present)

- Review projects for code compliance; advise City Council on code amendments, master plans, and land use.

### Bend YIMBY Lead — Bend, Oregon (2021 - 2024)

- Advocated for affordable housing, transportation, and sustainability; organized community events with local groups.

## Technical Experience

- **Languages:** TypeScript, JavaScript, Go, Python, C, Dart, Java, Kotlin, R, SQL, MongoDB
- **Frameworks/Development Tools:** Cloudflare (Workers, Durable Objects, D1, R2, Queues, Workflows), Astro, React, Vite, Hono, Node.js, Better Auth, Auth0, Zod, Docker, pnpm/Turborepo, AWS, Bash, Flutter, Git, GitHub, MySQL
- **Workflow/Other:** GitHub Actions (CI/CD), Playwright, Vitest, Wrangler, Jupyter, Linux, TDD, Vim, VS Code
