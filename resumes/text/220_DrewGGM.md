# Andrew Garcia Mosquera

**Software Engineer · Founder of Lyroo**

[contact@andrewgarcia.dev](mailto:contact@andrewgarcia.dev) | +57 320 657 4470 | <https://andrewgarcia.dev> | Armenia, Quindio, CO

- **LinkedIn**: [andrewgarciam](https://linkedin.com/in/andrewgarciam)
- **GitHub**: [DrewGGM](https://github.com/DrewGGM)

## Summary

Software engineer and founder of Lyroo S.A.S, a Colombian startup building LyrooPOS — an offline-first point of sale with an embedded DIAN electronic invoicing engine. Specialized in backend development and application architecture (Java/Spring Boot, Go, hexagonal architecture). Currently building core banking systems at COFINCAFE and full-stack client software at JAMS Technologies, while leading product and engineering at Lyroo. Strong foundation in QA, clean code and agile methodologies.

## Experience

### Junior Software Developer — Financiera Cofincafé (Cooperativa de Ahorro y Crédito) (2026-08 – Present)

Hired into a permanent engineering role after the internship, continuing on the cooperative's core banking platform.

- Developing and maintaining features on the Apache Fineract core banking system
- Supporting financial products and banking module configuration in production

### Full Stack Developer — JAMS Technologies (2026-04 – Present)

Building custom web and mobile software for clients at a Colombian development studio, from MVPs through to scalable enterprise platforms.

- Developing full-stack features across the front end, API and database
- Delivering client projects to production against agreed scope and deadlines

### Development Intern — Financiera Cofincafé (Cooperativa de Ahorro y Crédito) (2026-01 – 2026-07)

Assisted in the development and support of the core banking system using Apache Fineract and Mifos.

- Helped implement financial products and configure banking modules
- Resolved issues and contributed to system improvements
- Worked with the Apache Fineract and Mifos open-source banking platform

### Founder & Lead Software Engineer — Lyroo S.A.S (2025-05 – Present)

Founded Lyroo, a software startup for Colombian SMBs: LyrooPOS — a desktop point of sale with an embedded DIAN electronic invoicing engine (offline-first, unlimited invoicing with no per-document fees) — and Lyroo Build, a boutique custom software studio.

- Built LyrooPOS end-to-end: Go (Wails) backend with 31+ services + React 18 frontend over PostgreSQL — v1.2 in production, first active customers since July 2026
- Engineered an embedded DIAN e-invoicing core (UBL 2.1) — unlimited electronic invoicing without third-party APIs or per-folio costs
- Designed offline-first architecture: local data with AES-256 encrypted cloud backups, real-time kitchen/waiter apps via WebSocket, Bold payment terminals
- Lead product, engineering, sales and customer onboarding, including DIAN digital-certificate management for clients

## Education

- **Institucion Universitaria EAM** — Bachelor's Degree Software Engineering (2023-02)
- **TripleTen LatAm** — Bootcamp QA Engineer (2024-12 – 2025-06)
- **Next U** — Course Web Developer (2022-02 – 2022-02)

## Skills

- **Languages**: Java, Go, TypeScript, Python, SQL
- **Frameworks & Libraries**: Spring Boot, React, Node.js, Next.js, Angular, Wails, Selenium
- **DevOps & Tools**: Git, Docker, Cloudflare (Pages/D1/R2), Scrum
- **Software Engineering**: OOP, Design Patterns, Data Structures, Clean Code, Hexagonal Architecture, Microservices
- **Areas of Expertise**: Backend & Frontend Development, Software Architecture, QA, Usability

## Projects

### [LyrooPOS — Restaurant Point of Sale](https://pos-system.v1.andrewgarcia.dev)

Lyroo's flagship product: a desktop point of sale for Colombian restaurants, in production at v1.2 with paying customers since July 2026. Touchscreen sales, real-time kitchen and waiter apps over WebSocket, inventory with automatic deduction and split billing.

### Lyroo DIAN Engine

The proprietary core behind every Lyroo product: UBL 2.1 XML for invoices, credit and debit notes, support documents, POS and payroll; XAdES-EPES signing with PKCS12 certificates; CUFE/CUDE/CUNE hashing; WS-Security SOAP transmission to the DIAN VPFE; and PDF rendering for both A4 and 80mm thermal. Embedded as plain Go calls rather than a separate API server to deploy.

### Liria — Vertical micro-drama platform

A streaming platform for vertical micro-dramas (50–100 episodes of 1–2 minutes) and AI-assisted comics, with a co-creating community and radical-transparency monetization: coins that never expire, full price shown up front, server-side verified rewarded ads, and one-click VIP cancellation. Built on a double-entry, idempotent coin ledger with a three-way unlock gate (free / coins / ad).

### Lyfin — Personal finance for Colombia

A personal finance app for Colombia — expenses, debts, budgets and payment reminders — across an Android (Kotlin/Compose) and a PWA (React/TS) client. Everything works offline and lives encrypted on the device. Money is integer minor units only (COP has no cents), and the two clients are kept in lockstep by shared golden vectors both test suites run in CI, since there is no shared KMP layer.

### LyDeck — Control deck for coding agents

A GPU-rendered terminal that doubles as the control panel for the CLI coding agents you already use. Approvable diffs, live token and cost, MCP servers and permissions edited in a real UI that writes your CLI's own native config files, a lane-per-worktree visual Git client, and an embedded local model for offline command help. Agent-neutral by design: no account, no telemetry.

### [AI Content Bot](https://ai-content-bot-demo.andrewgarcia.dev)

Generates reels, carousels, posts and code-rendered motion videos for any brand, driven by ANY coding agent (Claude Code, Codex, Gemini CLI, Cursor…) or any OpenAI-compatible LLM API, OpenRouter or Ollama.

### Project Blueprint

Turns a raw idea into a validated, code-ready blueprint before a line of code is written, through five gated phases: frame, discover, architect, harden, plan. Each phase has an exit gate, and the ceremony scales to the size of the work (Lite / Standard / Full). Portable across Claude Code, Cursor and the wider agent-skills ecosystem.

### [QR Permanente](https://qr.andrewgarcia.dev)

A fully static QR generator with 10 preloaded templates (URL, restaurant menu, WiFi, vCard, payments, calendar events…), six dot styles, gradients, a logo embedded in the SVG rather than overlaid, and export to SVG, PNG, JPEG or WebP. Because nothing is stored server-side, the codes can never break or expire.

### VetApp — Veterinary clinic management

Full-stack management system for veterinary clinics: owners and pets, appointments and medical consultations, vaccinations, treatments, and reminders. The API follows Domain-Driven Design across domain, application, infrastructure and interface layers, with MapStruct mapping and OpenAPI docs; the client is an Angular 19 SPA with Tailwind.

### Airbnb-style booking platform

A property rental platform covering the full booking flow: JWT authentication with role-based access, property listings with images and amenities, availability and reservations. The API is NestJS with Prisma over MySQL and cache-manager; the client is Vue 3 with Pinia stores, Vue Router and Playwright end-to-end tests.

### UniLocal — Discover local businesses

A Jetpack Compose app for finding and rating nearby shops, restaurants and services. Interactive Mapbox map with category filters, place creation with photos and schedules, reviews, favourites, and a moderator role with an approval queue and statistics. Firebase Auth and Firestore for the backend, Cloudinary for image uploads, full Material 3 light and dark themes.

### BondBox — Collaborative family organizer

A web platform for families to organize together: tasks and calendar, shared inventory, group communication and household finances. Built by a team of four; I owned the Bondy AI assistant and the finance module. React 18 with Zustand, React Hook Form and Zod validation, tested with Vitest and shipped in Docker behind nginx.

### ApiTravel — Travel booking API

A REST API for browsing and booking travel packages, covering customers, trips, day-by-day itineraries and reservations. Domain-Driven Design splits domain, persistence and web layers; business rules such as unique emails and valid date ranges are enforced in the domain and covered by unit tests, with the surface documented via OpenAPI.

### [Fuse — Daily chain reaction](https://fuse.andrewgarcia.dev)

A daily chain-reaction puzzle: place five pieces, release a spark, and watch it bounce and light the board. Everyone gets the same board because it is derived from the date, so there is nothing to fetch before you can play. No engine and no game framework — a canvas, and rules that live in a pure simulation module with no DOM, no network and no clock in it.

### [Rummikub — Real-time multiplayer](https://rummikub.andrewgarcia.dev)

Open it with a link and play from any phone, 2 to 8 players, running entirely on Cloudflare's free tier. One Durable Object per room holds the game and its WebSockets, and the Hibernation API means an idle table costs nothing. The rules live in a pure engine with no React, no network and no clock in it.

### Encubierto

A story-driven isometric game built in Unity across a dozen hand-built scenes. Custom dialogue systems per character and level, an inventory with usable items, trigger-based encounters and suspicion zones, a persistent settings system for audio and text, and a full menu-to-credits flow.

### The Garden's Curse

A Unity game built around a sequence of levels with their own environments, materials and soundtrack, from an opening scene through to credits. A second run at game development after Encubierto, focused on tightening the environment art and audio design.

## Certificates

- Spring Boot: Backend Enterprise Professional Certificate — Dev Senior Code — 2025-12
- QA Engineer Bootcamp — TripleTen LatAm — 2025-06
- Scrum Fundamentals Certified (SFC) — VMEdu inc — 2024-02
- Desarrollo Web y UX/UI — Next U — 2022-02
- DevOps, APIs and Microservices Architecture Fundamentals — Udemy — 2025-02
- Angular — Edutin Academy — 2025-03
- Spring Framework — Udemy — 2025-05

## Languages

- Spanish — Native
- English — Professional
