# Duncan Wood

Washington, D.C. Metro Area | [duncanwoodpro@gmail.com](mailto:duncanwoodpro@gmail.com) | Portfolio: [duncanwoodpro.netlify.app](https://duncanwoodpro.netlify.app) | LinkedIn: [linkedin.com/in/duncanwoodpro](https://linkedin.com/in/duncanwoodpro) | GitHub: [github.com/Duncan-Wood](https://github.com/Duncan-Wood)

## Summary

Full-stack software engineer supporting NASA's Space Communications and Navigation (SCaN) program at ASRC Federal, with 3+ years of professional experience building and maintaining production web applications across the front end, back end and database. Before ASRC, owned a 70+ customer multi-tenant platform end to end, shipped reporting and LLM features on Ruby on Rails, and cut infrastructure costs through traffic analysis and query work. A writing and rhetoric background shows up in clear documentation, test plans and handoffs.

## Technical Skills

- **Languages:** JavaScript / TypeScript, SQL (PostgreSQL, BigQuery), ColdFusion, Ruby, Python (FastAPI, Flask), Node.js, HTML, CSS.
- **Frameworks & CMS:** Ruby on Rails, React, Next.js (App Router), jQuery, Hotwire (Turbo/Stimulus), Tailwind CSS, Contentful.
- **APIs, AI & Security:** REST APIs, LLM API integration, RAG and vector embeddings, Auth/OAuth, CSRF/XSS remediation.
- **Cloud & DevOps:** GCP (Cloud Run, Functions, Cloud Tasks, Secret Manager), Vercel, Docker, Git / GitHub Actions (CI/CD), Sentry, PostHog.
- **Testing & QA:** RSpec, Capybara, Playwright, pytest.

## Experience

### Web Developer — ASRC Federal (October 2026 – Present)

- Web developer on ASRC Federal's web team supporting NASA's Space Communications and Navigation (SCaN) program.
- Build and maintain web applications across the front end, back end and database layers using ColdFusion, JavaScript, HTML and SQL.

### Software Engineer — EcoMap Technologies, Inc. (April 2025 – July 2026)

- **Platform Ownership:** Became the sole engineer on a 70+ customer multi-tenant white-label platform after its original team left, keeping escalations under 3 a month while shipping features, then led the engineering side of moving customers to a replacement product.
- **Decommissioning Pipeline:** Built and ran a safety-checked deletion pipeline (export, verify record counts, delete, confirm empty, dry-run by default) to decommission sub-applications and databases across 50+ client environments with no data loss.
- **Reporting & Analytics:** Shipped ~93 merged pull requests to the flagship Ruby on Rails platform, including the Population Trends and Business Formation & Survival report modules built on BigQuery over federal datasets.
- **AI / LLM Integration:** Generalized a colleague's single-report LLM summarization service into a shared concern the whole report suite uses, integrated three more report modules onto it, and migrated a production RAG chatbot's embedding model for an estimated 5x lower embedding cost.
- **Cost & Performance:** Traced a sudden doubling of the Algolia search bill to bot traffic through search-log analysis and shipped several rounds of request filtering and rate limiting that brought monthly costs back to baseline. Rebuilt slow queries as raw SQL and removed N+1 queries to fix user-reported timeouts.

### Jr. Full Stack Engineer — EcoMap Technologies, Inc. (October 2023 – April 2025)

- **Update Detector:** Built from an empty repo as lead developer: an internal Next.js, TypeScript and Supabase tool the data team uses to review, accept or reject proposed changes to asset data before they go live.
- **White-Label Platform:** Developed features and ran weekly deployments for a multi-tenant white-label platform built in Bubble and backed by Firebase, GCP and Algolia, improving the Algolia indexing pipeline, asset sync logic and Postmark email infrastructure.

### Contract Full-Stack Developer — Mighty Crow (Remote) (January 2025 – November 2025)

- **Compliance Engine:** Designed a rule-based compliance engine that automates real-time housing-certification cascades across regulatory registries, using Xano database triggers and functions on the backend, fired by actions in the WeWeb frontend.
- **HIPAA-Compliant Microservice:** Independently designed and deployed a HIPAA-compliant document-conversion service (Python/Flask) on GCP Cloud Run with CI/CD, encryption controls and a full automated test suite, replacing a commercial alternative.
- **Form Builder:** Built a general-purpose form builder from a loose spec (form bundling, anonymous public submissions), documenting the data-modeling tradeoffs and writing the technical handover.

## Projects

- **Kickball Field View:** A free lineup page for kickball teams: the captain keeps the lineup in their own Google Sheet and players open one link to see positions by inning, kicking order and season totals (JavaScript, Cloudflare Workers, Google Sheets API, OAuth).
- **Melee Power Rankings:** Power rankings for three Super Smash Bros. Melee series built from every set on start.gg, with Glicko-2 ratings, head-to-head records with win odds and a top-20 countdown reveal (React, Vite).

## Education

- **General Assembly** — Software Engineering Immersive (Completed April 2023)
- **University of Central Florida** — B.A. in Writing and Rhetoric (Graduated May 2020) | Minor in Diversity and Social Inequality
