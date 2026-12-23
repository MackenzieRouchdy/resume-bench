# Sachin Raja

[github.com/sachinraja](https://github.com/sachinraja) | [linkedin.com/in/s4chinraja](https://www.linkedin.com/in/s4chinraja/)

## Education

### University of California, Los Angeles — BS in Computer Science (September 2023 – Present (expected June 2027))

## Experience

### Software Engineer Intern — Archil (June 2026 – September 2026)

- Worked on a distributed filesystem optimized for agentic (low latency, high concurrency) workloads and high throughput data storage
- Optimized mounting the filesystem on multiple clients with a distributed leasing system, reducing per-write latency by cross-AZ latency (1-2 ms) and utilizing correctness tools (Antithesis) to ensure consistency
- Designed and implemented sandbox networking primitives, including a firewall with IP/domain filtering and credential brokering, enabling users to secure untrusted workloads, such as agents
- Implemented "serverless SQLite" on top of the distributed filesystem for multi-tenant systems that can scale to high read throughput

### Software Engineer Intern — Datacurve (January 2026 – March 2026)

- Architected an end-to-end data pipeline for a frontier AI lab to improve the performance of an LLM on machine learning tasks and delivered reinforcement learning environments
- Performed evaluation of frontier model to determine failure modes to target for data collection, quantifying the importance of each area of improvement
- Implemented comprehensive quality checks on collected data to ensure a high-quality reward for post-training a model
- Interfaced closely with researchers to understand model underperformance and data needs and standards

### Software Engineer Intern — Vercel (June 2025 – September 2025)

- Implemented [request collapsing](https://vercel.com/blog/cdn-request-collapsing) and origin shielding for Vercel's global Content Delivery Network impacting 25 requests/second, serving them from Vercel's distributed cache instead of the origin server
- Implemented a multilayered locking system which added greater cache coherency and intra-region and node synchronization
- Refactored the codebase to support streaming responses from the Vercel proxy to the client for a faster time to first byte

### Software Engineer Intern — Vercel (June 2024 – September 2024)

- [Streamlined the process of creating and updating backend API services](https://x.com/cramforce/status/1835866844378575235), enabling continuous deployments and reducing the time to deployment from up to a day to a few minutes
- Proposed and developed a reverse proxy handling over 3k requests/second to 80 backend services
- Utilized container orchestration and IaaS technology to manage the deployment of services
- Built a robust alert system for API services ingesting logs from distributed systems and catching 2 incidents
- Wrote internal documentation including an RFC and runbook

### Project Lead — [tRPC](https://trpc.io) (November 2021 – September 2023)

- Led the development of an open-source library making TypeScript server-client communication effortless
- Grew the project to 30,000 GitHub stars and 250,000 weekly downloads
- Co-led the development of a major version, [optimizing TypeScript types](https://trpc.io/blog/typescript-performance-lessons) to significantly reduce typechecking time and improve developer experience
- Developed codemods to automate migrations and framework integrations (Vite, Bun, etc.) to expand library usage

## Technical Skills

- **Languages**: Rust, Go, C++, JavaScript, TypeScript, Python, HTML/CSS, Java, SQL
**Frameworks**: Kubernetes, Terraform, AWS
**Developer Tools**: Git, Docker
