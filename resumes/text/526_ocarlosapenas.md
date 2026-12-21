# Carlos Apenas

**{'default': 'Senior Backend and DevOps Engineer', 'ai': 'Senior Backend Engineer, agentic engineering on production systems', 'fde': 'Senior Backend Engineer, production systems end to end', 'linkedin': 'Senior Backend and DevOps Engineer | PHP, Laravel, AWS, Linux | Runs AWS infrastructure and releases for a 25M+ pageviews/day platform | Agentic engineering with Claude Code and MCP | Root cause analysis'}**

[cv@carlosapenas.dev](mailto:cv@carlosapenas.dev) | <https://carlosapenas.dev> | Ponta Grossa, BR

- **LinkedIn**: [ocarlosapenas](https://www.linkedin.com/in/ocarlosapenas)
- **GitHub**: [ocarlosapenas](https://github.com/ocarlosapenas)

## Summary

{'default': ['Backend and DevOps engineer with 15 years in production systems, specializing in PHP, Laravel, AWS, Linux, Docker and CI/CD.', 'Runs the backend services, AWS infrastructure and weekly release train for a U.S. adtech platform serving 25M+ pageviews per day, after delivering software for education, marketing, automotive retail, e-commerce, financial services and government.', 'Strongest at root cause analysis that ends in automated prevention: CI quality gates, deploy verification with rollback and alerting.'], 'ai': ['Backend engineer with 15 years in production systems, specializing in PHP, Laravel, AWS and agentic engineering with Claude Code and MCP.', 'Owns the backend services, AWS infrastructure and releases for a U.S. adtech platform serving 25M+ pageviews per day, after delivering software for education, marketing, automotive retail, e-commerce, financial services and government.', 'Directs coding agents on real brownfield code with Claude Code skills, MCP tooling and multi-agent workflows with adversarial review, and treats agent output as a hypothesis until tests, logs and runtime data confirm it.'], 'fde': ['Backend engineer with 15 years shipping and running production systems, specializing in PHP, Laravel, AWS, Linux and Docker.', 'Owns backend services, AWS infrastructure, releases and incident response for a U.S. adtech platform serving 25M+ pageviews per day, after delivering software for education, marketing, automotive retail, e-commerce, financial services and government.', 'Fluent in English and used to working remotely with U.S. teams.'], 'linkedin': "Backend and DevOps engineer with 15 years in production systems, working remotely from Brazil with U.S. teams.\n\nBackend: PHP, Laravel, REST APIs, MySQL/MariaDB, Redis. Cloud and DevOps: AWS, Linux, Docker, GitHub Actions, OpenTofu, Ansible. AI: Claude Code, MCP, multi-agent workflows. Markets: adtech, education, marketing, automotive retail, e-commerce, financial services and government.\n\nI started programming as a teenager. My friends and I played GTA San Andreas, found a way to play our own music on the in-game car radios, and decided to build our own web radio, website included. I have always liked taking things apart to see how they work inside, and backend work is the software version of that. Infrastructure came next: containers and virtualization, even before Docker, showed me how to stop code that works on a developer's machine from failing in staging or production. At AdMetricsPro I put that into practice: I earned the AWS certification and went on to design and run the production infrastructure myself.\n\nToday I run the backend services, AWS infrastructure and weekly multi-repository release train for a U.S. adtech platform that serves 25M+ pageviews per day. Recent work: a VPS-to-AWS migration that moved a 250 GB database with under 2 hours of downtime, an AWS spend cut of about 25%, an org-wide CI quality gate, and post-deploy verification with automatic rollback.\n\nWhat I do best is root cause analysis that ends in prevention: I debug to the actual cause, prove it is neutralized, and add the check or alert that keeps it from coming back.\n\nI also direct coding agents on real brownfield code: Claude Code skills, MCP tooling and multi-agent workflows with adversarial review, where agent output stays a hypothesis until tests, logs and runtime data confirm it."}

## Experience

### {'default': 'Senior Backend Engineer', 'fde': 'Senior Backend and Infrastructure Engineer'} — AdMetricsPro (2023-07 – Present)

Backend services, AWS infrastructure and releases for a U.S. programmatic advertising platform. Contractor through Proxify from Jul 2023; hired directly as a full-time employee in Jun 2024.

- Architected and executed the move from a VPS to AWS (EC2, RDS, ALB, ACM) as the sole engineer, including a 250 GB MariaDB migration with under 2 hours of downtime.
- Build and operate PHP/Laravel APIs and queue-driven ingestion services on AWS that scaled from 20M+ to 25M+ pageviews per day.
- Coordinate the weekly release train across 5 services with GitHub Actions, cutting it from about 2.5 hours of manual SSH work to under 10 minutes, with atomic deploys and automatic rollback on failure.
- {'text': 'Cut AWS spend by about 25% with right-sizing, RDS Reserved Instances and Compute Savings Plans.'}
- {'text': 'Created an org-wide GitHub Actions quality gate (Infection mutation testing, PHPStan, PHPMD, Deptrac) and raised a mutation score from 69% to 93% as an acceptance criterion.', 'tags': ['backend', 'linkedin']}
- {'text': "Integrated Stripe billing, carried the PCI DSS SAQ A remediation through confirmation by moving card entry to Stripe's Payment Element with a per-tenant canary rollout, and closed 26 of 29 dependency security advisories with self-hosted Renovate.", 'tags': ['backend', 'fde']}
- {'text': 'Built Claude Code skills and MCP-based tooling for branch creation, the weekly release train and the dependency security cycle; no deploy from a wrong branch since the branch skill shipped.', 'tags': ['ai']}
- {'text': 'Run multi-agent workflows on legacy multi-repository code with worktree-per-epic isolation, adversarial review by a fresh agent and a triple-evidence rule; with one coordinating session dispatching approval-gated agent sessions, shipped a payments compliance epic across several repositories to production in three weeks.', 'tags': ['ai', 'fde', 'linkedin']}

### Senior Software Engineer — Revenda Mais (2022-03 – 2023-05)

SaaS for car dealership management.

- Main engineer on the rebuild of the core product, from a Yii 1.1 monolith on end-of-life PHP 5 to a Laravel REST API on PHP 7 and a separate Vue.js frontend, with unit and feature tests; the more common stack let the team grow by 37% in 2022.
- {'text': 'Cut image-processing servers from 6 to 2 with an AWS Lambda proof of concept, lowering infrastructure cost by about 30%.'}

### Senior Software Engineer — Softeo Tecnologia (2019-10 – 2022-03)

Platform where the franchisees of an advertising network create and manage marketing media.

- Introduced Docker, CI/CD pipelines and code review to the team, building the Docker setup and pipelines from scratch and training the developers to use them.
- Replaced manual billing with integrated payment methods and recurring subscriptions, and built PDF tools that let franchisees create marketing artwork in minutes instead of waiting days for a designer.

### Software Engineer — Military Police of Paraná (PMPR) (2013-11 – 2022-01)

In-house software for a Brazilian state police force.

- Designed and built Luure end to end, a Laravel and MySQL system for the intelligence unit that replaced paper and spreadsheet records; it grew from a pilot with 5 officers in one battalion to every battalion in the state and cut report preparation from several weeks to a few days.
- Ran an authorized penetration test with SQLMap on an internal application and found a critical SQL injection; it was fixed, and the work earned a formal commendation in the official bulletin.

### Freelance PHP Developer — ICoop Sistemas (2019-07 – 2020-09)

Decision-support tools for the branches of a credit union network.

- {'text': 'Migrated 100+ databases to Google Cloud and introduced Git for version control.'}

### Freelance PHP Developer — Make Acelerador de Vendas (2018-01 – 2019-07)

### Freelance PHP Developer — Dr. Designs (2013-11 – 2018-01)

### Mid-Level Software Engineer — Revenda Mais (2013-01 – 2013-10)

### PHP Developer — WebStorm Internet (2011-03 – 2013-01)

## Education

- **Federal University of Technology – Paraná (UTFPR)** — Technologist degree (3-year undergraduate) Systems Analysis and Development (2008 – 2012)

## Skills

- **Backend**: PHP 8, Laravel, Lumen, REST APIs, OpenAPI/Swagger, OAuth2, queues and async jobs, Stripe, Python (scripting and tooling)
- **Cloud and operations**: AWS (EC2, RDS, ALB, ACM, ElastiCache, Lambda, S3, SQS, SNS), Google Cloud, DigitalOcean, Linux (Debian, Amazon Linux), Bash and shell scripting, Nginx, Apache, Docker, Cloudflare
- **IaC and CI/CD**: GitHub Actions, OpenTofu, Ansible, Renovate, release automation, automated rollback
- **Data**: MySQL, MariaDB, PostgreSQL, Redis/Valkey, MongoDB
- **Quality and reliability**: PHPUnit, TDD, mutation testing (Infection), PHPStan, root cause analysis, postmortems
- **Agentic engineering**: Claude Code (custom skills, MCP, multi-agent workflows), Cursor, verification loops
- **Frontend**: Vue.js, JavaScript
- **Collaboration**: Scrum, code review, mentoring

## Projects

### Infrastructure as code homelab

Personal Proxmox production environment, fully declarative.

- {'text': 'Rebuilt it with OpenTofu and Ansible (10 roles), then destroyed and recreated production from code in under 20 minutes to prove recovery.'}
- CI with fmt and validate, tflint, ansible-lint, gitleaks and zizmor; Renovate updates; offsite backups with failure alerts and a dead man's switch.

### QuietRadar

SaaS that monitors adblock filter lists.

- {'text': 'Founder and sole engineer; in validation, on hold since Jun 2026.'}

## Certificates

- AWS Certified Cloud Practitioner — Amazon Web Services — 2024-04 — https://www.credly.com/badges/1a0e2486-27ee-427d-9dc2-e0f01bf495a1
- EF SET English Certificate 71/100 (C2 Proficient) — EF SET — 2022-07 — https://www.efset.org/cert/dKA1SG
- Introduction to Digital Currencies — University of Nicosia — 2022-03 — https://app.block.co/certificate/0506953b-e288-4546-8887-913e3c52603c/

## Languages

- English — C2 Proficient, EF SET 2022
- Portuguese — Native

## Volunteer

- Renovo Church — Volunteer Senior Software Engineer — 2020-05 — 2023-07
- TALKNTALK — English Conversation Facilitator — 2022-11 — 2025-09
