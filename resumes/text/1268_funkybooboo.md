# Nate Stott

Linkedin: nate-stott1 | Github: funkybooboo | ### Nate Stott · Résumé (December 2026)

## Summary

Software Engineer II at Progress Software working on real-time data ingestion on the Domo platform, across Java, C++, and Go services. M.S. in Computer Science at Utah State University, graduating summer 2027, with published research in IEEE and ACM. Strong advocate for clean architecture, test-driven development, and twelve-factor methodology. Linux user with hands-on systems programming through personal projects.

## Skills

Languages | Python, JavaScript/TypeScript, Java/Kotlin, C/C++, Rust, C#, Go, Ruby, Bash/Zsh, SQL, HTML/CSS, Lua, Haskell, Nix, Dart, x86 Assembly.

Backend | SpringBoot, Django, Flask, Rails, .NET/ASP.NET, Node/Express, Hono, Gin, Tokio; REST APIs, GraphQL, WebSockets, gRPC, OAuth 2.0, SAML, OpenID Connect.

Frontend | React (Query, Native), Vue, Svelte/SvelteKit, Next.js, Electron, Jetpack Compose, Flutter; Tailwind, Bootstrap, Sass; Webpack, Vite, ESBuild.

Data Engineering | Databricks, Snowflake, BigQuery, Kafka, Elasticsearch; ETL pipelines, data warehousing, stream processing.

Databases | PostgreSQL, MySQL, MongoDB, Redis, SQLite, DynamoDB, Neo4j, Pinecone, Qdrant; ORMs (Hibernate, SQLAlchemy, Prisma, Drizzle, Entity Framework, SeaORM).

Cloud & DevOps | AWS (EC2, S3, Lambda, RDS, ECS/EKS, CloudFormation); GCP (Compute, Cloud Run, Functions); Azure (App Service, AKS, DevOps); Cloudflare (Pages, Workers, D1, R2, KV); Hetzner Cloud, Backblaze B2; Docker, Kubernetes, Terraform; Jenkins, GitHub Actions, GitLab CI/CD; Traefik, Nginx, Apache; Keycloak, OAuth/OIDC; Datadog, Sentry, LogRocket.

AI/ML | PyTorch, TensorFlow, NumPy, Pandas, SciPy, Scikit-learn, Gymnasium; LSTMs, neural networks, reinforcement learning; OpenAI API, Hugging Face, Ollama.

Development Tools | Git, GitHub, GitLab, Neovim, JetBrains, VS Code; Docker Compose, Postman, Selenium, Cypress, Playwright; Jest, JUnit, pytest, Vitest; mise, Nix flakes.

Systems | Linux (Arch, NixOS, Debian, RHEL, Omarchy), FreeBSD, Windows, macOS; systemd, QEMU/KVM, VMware, Multipass; Proxmox VE, TrueNAS Scale; SSH, Tailscale, OpenSSH.

## Experience

### Software Engineer II — Progress Software (Sep. 2026 - Present)

American Fork, Utah

- Title became Software Engineer II when Progress Software acquired Domo; same data core team, now working on real-time data ingestion on the Domo platform.
- Ship features across Java, C++, and Go services for DataSet ingestion, query execution, and data transformation, owning them end-to-end, from design through rollout.

### Associate Software Engineer — Domo (Sep. 2025 - Sep. 2026)

American Fork, Utah

- Built and shipped features across Java, C++, and Go services in Domo's data core, the query engine that runs the platform: DataSet ingestion, query execution, data transformation.
- Implemented Debezium-based CDC pipelines for real-time data replication across distributed data sources.
- Debugged CRIs that crossed Adrenaline DataFlow, Domo's custom database internals, and several services' call stacks, fixing correctness bugs and speeding up queries at the storage layer.
- Joined customer support calls to diagnose live data integration failures and get customers unblocked.
- Represented the data core team at Domopalooza, Domo's annual user conference, talking with enterprise customers about the platform.
- Started as a Software Engineer Intern and came on full time after leading a team of 3 to consistent sprint delivery and shipping production connectors to BigQuery, Snowflake, Redshift, and Databricks with OAuth, schema mapping, and cursor-based pagination.

### Graduate Teaching Assistant — Utah State University (Aug. 2025 - Apr. 2026)

Logan, Utah

- Taught lectures and labs for CS5110 (Multi-Agent Systems) and CS3450 (Introduction to Software Engineering).
- Mentor students on software development best practices, design patterns, and real-world engineering challenges, preparing them for professional careers.
- Achieved 95% student satisfaction rating through organized study groups and office hours; nominated for TA of the Year 2025.

### Junior Software Engineer — Provider Resources Inc (Oct. 2024 - Sep. 2025)

Erie, Pennsylvania

- Championed Test-Driven Development (TDD) adoption, increasing code coverage from 40% to 85%.
- Led Docker containerization initiative, reducing deployment time from 2 hours to 15 minutes and improving environment consistency across 5 development teams.
- Migrated team from Azure DevOps to GitHub with CI/CD pipeline automation, reducing build times by 35%.
- Built workflow automations with n8n and custom scripts that removed recurring manual work across departments.
- Developed full-stack internal applications using .NET (C#) and React, delivering 8 production features.

## Projects

### Creator & Maintainer — Erledigen — Full-Stack Task Management (2024 - Present)

Personal Project

- Architected a full-stack task manager as a TypeScript monorepo with a SvelteKit (Svelte 5) frontend and a Bun backend, using an adapter-pattern architecture with a repository pattern for data access.
- Shipped real-time WebSocket sync, natural-language recurring tasks and habits, and a keyboard-first command palette on an OpenAPI API validated with Zod, tested via Bun's test runner, Playwright E2E, and Bruno API tests.

### Creator & Maintainer — LazyCSV — Terminal UI for CSV Files (2024 - Present)

Personal Project

- Built a blazingly fast terminal UI (Rust) for CSV files with vim-style navigation and memory-mapped I/O, handling files larger than RAM with a small memory footprint for mouse-free data exploration in the terminal.

### Creator & Maintainer — khem — Artificial Chemistry Runtime (2026 - Present)

Personal Project

- Building a zero-dependency Rust simulation of 3D worlds of atoms: ten real elements with real valences and electronegativities, bonds forming and breaking by Boltzmann probabilities against real bond-energy tables, steered by VSEPR geometry and validated against a measured five-gate ladder from stability toward replication and selection.
- Designed a Verilog-style hardware description language for matter (.kem) that composes worlds bottom-up from element to molecule to strand to cell, with deterministic byte-identical seeded runs and a one-JSON-event-per-line output contract.

### Creator & Maintainer — Homelab — Proxmox Virtualization Cluster (2026 - Present)

Personal Project

- Run a 5-node Proxmox VE cluster (four x86_64 compute nodes plus an ARM Raspberry Pi quorum witness) hosting dozens of HA-managed LXC containers, with TrueNAS Scale NFS providing shared storage and nightly vzdump backups.
- Handle cluster operations end to end: Tailscale mesh access, per-service TLS ingress, NFS kernel-thread recovery, stale backup-lock clearing, and HA failover across mixed x86/ARM nodes.

## Education

### M.S. in Computer Science — Utah State University (Aug. 2025 - Jul. 2027)

Logan, Utah

- Graduating summer 2027. Coursework in machine learning, high-performance computing (University of Utah supercomputers), and data mining. Published in IEEE and ACM. Nominated for TA of the Year 2025.

### B.S. in Computer Science — Utah State University (Aug. 2021 - Dec. 2024)

Logan, Utah

- Graduated with honors (3.8+ GPA). Nominated for Undergraduate Researcher of the Year 2024.
