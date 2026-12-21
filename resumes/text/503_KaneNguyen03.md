# Kane Nguyen

Ho Chi Minh City, Vietnam | [nguyenxuankha5371@gmail.com](mailto:nguyenxuankha5371@gmail.com) | +84915421830 | <https://kanenguyen.com>

- **LinkedIn**: kha-nguyen-29732a209
- **GitHub**: KaneNguyen03

## Summary

AI-native Fullstack Engineer. I direct a team of coding agents: builder agents write the code, a separate Claude Opus agent reviews it, and the merge rule is that CI and that reviewer both pass. Before that, 3 years of production experience across teams in Vietnam, Singapore and Korea: an AP automation platform that processes 4M+ e-invoices a month at Bizzi, a real-time chat and video backend at Cigro, and a canvas annotation workspace at Axpara.

## Projects

### [Moon Rabbit Tea Garden](https://github.com/KaneNguyen03/moon-rabbit-tea-garden)

A cozy idle game for phones in Unity 6 and C#, built by coding agents.

- One GitHub issue is one story and one pull request; a builder agent writes the change and hands over real command output
- A separate Claude Opus agent reviews the diff on its own checkout and posts a verdict; since 28 Nov 2026 the project's merge rule, a process and not branch protection, is green CI plus an approved QA verdict

### [Neon Arcade](https://arcade.tropicalphim.com)

A free game hub that runs in the browser, with online play in some of its games, written in Rust and compiled to WebAssembly on macroquad.

### [macroquad fix](https://github.com/not-fl3/macroquad/pull/1089)

Reported a bug where a font atlas that grows mid-frame deleted a texture still used by queued text, and wrote the fix, open for review upstream.

## Experience

### Software Engineer (Fullstack) — Bizzi (2025-11 – 2026-11)

*Ho Chi Minh City, Vietnam*

- B-eInvoice, an enterprise AP automation platform processing 4M+ e-invoices a month for Masan Consumer, Wincommerce, GS25 and KingFoodMart
- Refactored the Report Service with database streaming and async chunked processing, cutting export time for 1M+ record datasets from 45 minutes to 5 (89% faster, ~9× throughput)
- Built the 3-Way Matching UI for invoice-PO-GR reconciliation, used daily by AP teams before payment approval
- Owned the Processing and Validation Services: XML/PDF invoice parsing and automated compliance validation rules
- Architected a unified GraphQL schema layer and webhook endpoints for multi-client integrations
- Designed the Admin Configuration Panel so non-engineering teams self-serve vendor settings and PO parsing rules

### Software Engineer (Fullstack) — Cigro (2025-08 – 2025-11)

- Built a real-time chat and video backend with NestJS, WebSockets and the Sendbird SDK for EveryTalk, a P2P communication platform
- Integrated Firebase for call signaling and handled React reconnection and call-state UI on the frontend
- Delivered IAP payment flows end to end

### Frontend Engineering Intern — FSoft (2023-12 – 2024-06)

- Developed enterprise frontend modules with React and React Query, contributing to component architecture and the data-fetching layer

### Frontend Engineer — Axpara (2022-09 – 2023-11)

- Built an image annotation workspace in React 18 and HTML5 Canvas with sub-50ms interaction latency on high-resolution blueprints (Project Claritas)
- Centralized annotation state with Redux Toolkit and gated admin features with client-side RBAC
- 30% increase in on-site engineer productivity by removing manual defect cataloging

## Education

### FSB — MSE (2026-04 – 2027-11)

- In progress, expected Nov 2027

### FPT University — BSE (2020-09 – 2024-06)

- GPA 3.21/4, Honors (Distinction)

## Certifications

- [AWS Certified Solutions Architect – Associate (SAA-C03)](https://www.credly.com/badges/4169d8df-6e83-41ed-a9c4-9a5246bfc991/public_url), Amazon Web Services, Nov 2026

## Skills

- **Languages**: TypeScript, JavaScript, C#, Go, Rust
- **Frontend**: React, Next.js, React Query, Redux, Zustand, Tailwind CSS, Angular, HTML5 Canvas
- **Backend**: Node.js, NestJS, Express, Fastify, GraphQL, REST APIs, WebSockets, Microservices
- **Data**: PostgreSQL, MongoDB, MySQL, Redis
- **Cloud & DevOps**: AWS, Docker, Nginx, Grafana, Prometheus, Git
- **Games**: Unity 6, macroquad, WebAssembly
- **Architecture**: CQRS, Saga Pattern, Clean Architecture
