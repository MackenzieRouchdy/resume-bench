# Fernando Arteaga

**Software Engineer - Passionate about technology - Team worker - Always available for a chat - Love sports, coffee, music and food**

[me@fernandoarteaga.dev](mailto:me@fernandoarteaga.dev) | <https://fernandoarteaga.dev> | Quebec, CA

## Summary

Software engineer with ~10 years building and operating cloud-native systems, specialized in platform engineering. Currently leading platform engineering for a virtual care platform handling PHI/PII across Canada.
My work sits on the reliability side of the platform: 99.95% availability sustained over 24+ months across ~150 microservices, on-call rotation, and a habit of turning incident findings into standards other teams inherit.
Comfortable owning a platform end to end (architecture, k8s, IaC, CI/CD, observability, security) and equally comfortable writing the runbook so the rest of the team can run it without me.

## Experience

### Lead Platform Engineer — Telus Health (March 2024 – Present)

Built and led the Platform Engineering team for MyCare, a virtual care platform handling PHI/PII for primary care, mental health, and prescription services across Canada. Owned the platform from cloud architecture down to developer experience for ~30 engineers shipping ~150 microservices.

- Held 99.95% availability across 24+ months against a 98% SLA, on a platform SLO of 99% of external requests completing under 3s over rolling 30-day windows. Carried on-call and ran COE postmortems through to closed action items.
- Standardized IaC across the org with a Terragrunt + reusable Terraform module system built against Telus CSO security standards, giving service teams secure defaults out of the box. Cut time-to-environment for new services and materially reduced SOC 2 audit prep effort.
- Shipped GitOps deployments with FluxCD and a reusable GitHub Actions library adopted across 200+ repos. Backend and frontend teams now deploy to production multiple times a day on a consistent, reviewable path with a known rollback.
- Migrated EKS via blue/green through 1.27 → 1.30 → 1.35 with no customer-facing downtime, upgraded 50+ RDS instances, and moved AMI patching onto a planned release cycle.
- Hardened the security posture end to end: tightened IAM and security groups and moved CI to self-hosted runners inside private VPCs.
- Cut infrastructure spend ~40% (~$300K/year) through fleet-wide modernization: decommissioned legacy infra and reclaimed ~24 TB of MSK/EBS storage by fixing topic retention policies. Availability and performance held flat throughout.
- Built the platform team from 2 to 7, then right-sized to 5. Set the hiring bar, wrote the runbooks new engineers onboard against (EKS upgrades, RDS migrations, AMI patching), and ran demos and lunch-and-learns that brought product engineers up the k8s curve and cut platform-team interrupt load.
- Built shared AI tooling for the team (Claude plugins and skills, including IaC scaffolding) and contributed to the org-wide skills repo, speeding up development and giving every engineer's AI-assisted work the same conventions and consistent results.

### Solution Architect (Part-time Contract) — Dimonoff (July 2023 – June 2026)

As the sole cloud engineer, designed and built the event-driven backend for RVE's Connect Portal, the new EV charger management platform Dimonoff delivered end to end (hardware, firmware, software, cloud) to replace RVE's legacy system. Live one year after development started, it manages ~10,000 chargers in production today.

- Designed the greenfield event-driven architecture (Redpanda, PostgreSQL + TimescaleDB, Redis on Kubernetes), sized to scale well past 10,000 chargers.
- Built fault-tolerant, duplicate-safe telemetry ingestion for high charger volumes, fine-grained authorization with SpiceDB, and an event service powering custom usage reports for RVE.
- Ran production end to end (IaC, CI/CD, on-call), shipping releases multiple times a week.
- Led the cloud workstream: produced the initial cost and effort estimate, planned every sprint, mentored internal engineers, and onboarded and reviewed RVE's developers.

### DevOps Engineer — Unity (January 2023 – January 2024)

Core DevOps engineer on a 3-person platform team that delivered the new Unity Cloud platform launch in 9 months, working on the Cloud Media Platform (asset storage & Digital Twins).

- Co-led the GCP → Azure migration of the Cloud Media Platform: ~10 services across 3 environments, with the Terraform codebase rewritten from scratch and new Helm charts and Skaffold-based CI/CD. Delivered on time for the launch.
- Cut the cluster node count by 70% with a node pool strategy that matched memory-optimized, GPU (3D processing, Digital Twin conversion) and standard workloads to the right hardware through node labels and affinities.
- Moved the platform's monitoring onto Unity's central observability stack, run by the o11y team, and set up its alerts and dashboards.

### Senior Full Stack Developer — Dimonoff (March 2021 – December 2022)

Three roles across IoT and mobility products over two years: Lead Developer on Tero Plus, DevOps lead on Fundamentum, then Solution Architect on RVE next-gen cloud.

- Tero Plus (Lead Developer): Led development of the React Native + Firebase mobile IoT app and its Angular admin platform, with device telemetry flowing through Google IoT Core into BigQuery.
- Fundamentum (DevOps): Helped lay the foundations of Fundamentum, Amotus' IoT PaaS, as it moved from a monolith to ~10 microservices on Kubernetes. Built the Helm charts the whole company deployed with, replaced the home-grown event bus with Kafka and later Redpanda, and set up CI/CD that let every team deploy on its own schedule.
- RVE (Solution Architect): Led the initial architecture phase and proof of concept for RVE's next-gen IoT charger platform, then returned in 2023 as a contractor to build it through to production.

### Full Stack Developer — Axes Network (September 2018 – March 2021)

Casino management SaaS for operators in Canada and the US.

- LID (Lead Backend): Took over the Java/Akka system that ran Ticket-In Ticket-Out (TiTo) and talked to the controller wired into the casino gaming machines. Led its breakup into Python microservices with Kafka and RabbitMQ, giving the LID a real API in place of a proprietary protocol only those two devices understood. That API became the foundation Cashdesk was built on.
- Cashdesk (Software Architect / Lead Backend): Architected a kiosk-style cashless operator platform on top of the new LID API, including an in-house IAM system modeled on AWS IAM for multi-tenant roles and permissions. Led the backend microservices and Angular frontend, and took it to production on Azure via Azure DevOps.

### Freelance Software Developer (March 2016 – September 2018)

Full-stack web apps for SMBs in hospitality and e-commerce (PHP/Yii2, MySQL), alongside my engineering degree.

### Software Developer Intern — Gamma S.A. (March 2016 – January 2018)

BI web application for industrial maintenance operations.

## Education

- **Technological University of Havana** — B.Eng. Computer Science Engineering (2013 – 2018)

## Skills

- **Kubernetes & delivery**: EKS, AKS, GKE, Helm, FluxCD (GitOps), GitHub Actions, Docker, Terraform, Terragrunt
- **Reliability & observability**: SLO definition, on-call, COE postmortems, Grafana, Prometheus, OpenTelemetry, Datadog
- **Distributed systems**: Kafka, MSK, Redpanda, RabbitMQ, PostgreSQL, TimescaleDB, Redis
- **Cloud**: AWS, Azure, GCP
- **Backend**: Python (FastAPI, Flask), Go (Gin), Node.js
- **Frontend**: Angular, SvelteKit, Vue/Nuxt, Tailwind
- **Security**: IAM design, SpiceDB, Kubernetes RBAC, secrets management, image scanning, network hardening, SOC 2 readiness

## Projects

### [The Easy Link](https://the-easy-link.web.app)

Effortlessly save and access your copied links across all your devices.

- Firebase
- Sveltekit

### [Dev Website](https://fernandoarteaga.dev)

Personal website for sharing my personal projects, experiences and knowledge.

- Astro

### Agent Kit

AI skills that make software development smoother and faster.

- Claude Code
- Agent Skills

### [Doodo Shop](https://doodo-dev.web.app)

E-commerce web store.

- Firebase
- Stripe
- Sveltekit

### Housemaking

Web application for household management.

- Firebase
- Angular

### Bookkeeper

Web application for personal finances management.

- FastAPI
- Angular
- MongoDB
- Elasticsearch

## Languages

- Spanish — Native speaker
- English — Full professional proficiency
- French — Full professional proficiency
