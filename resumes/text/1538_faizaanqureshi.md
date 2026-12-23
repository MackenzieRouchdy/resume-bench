# Faizaan Qureshi

[faizaanqureshi.com](https://faizaanqureshi.com) | [linkedin.com/in/faizaan-qureshi](https://linkedin.com/in/faizaan-qureshi) | [github.com/faizaanqureshi](https://github.com/faizaanqureshi)

## EXPERIENCE

### Distyl AI — AI Engineer (Aug 2026 – Present)

New York, NY

- Forward-deployed with a US health insurer whose prior authorization AI processes **5,000–10,000 cases nightly**. Partner with clinicians and engineers to define decision rules, test releases on site and resolve production incidents.
- Took over a stalled monitoring dashboard and built the first version in **18 days**. Simplified a nine-stage design to three workers that recover missed jobs and use an LLM to explain disagreements between model and clinician decisions.
- Fixed missing clinician data across **202,899 results** by correcting a parent-child join. Cut a quadratic query from **15+ minutes to 8 seconds**. The nightly pipeline now finishes in **about 14 minutes** after previously timing out at one hour.
- Found errors in about **22% of reference labels** while evaluating the LLM on 141 cases. Added human review for approvals with blank decision steps and replayed **344 recorded outputs** to verify that no previous decisions changed.
- Found that failing LLM calls ran for a median of **11.6 minutes** and generated **128,000 tokens** versus the usual 700. Built and tested a 24,000-token cap, a single retry and cancellation of parallel tasks on failure.
- Built **cascading cancellation** for AI evaluations so stopping a run aborts unfinished jobs and blocks new child executions.
- Led the **Okta migration across five teams**. Corrected 128 configuration entries to preserve access mappings for 150 systems.

### Casca (YC S23) — Software Engineer Intern (Feb 2025 – Jan 2026)

San Francisco, CA

- Mapped workflows on site with bank underwriters, then independently built Casca’s **reporting platform** from scratch.
- Proposed and built a **multimodal report generator**. Recreated Salesforce reports from screenshots and prompts in **about 10 minutes per report**, including manual review, without writing custom APIs or chart code.
- Used **breadth-first search** to find join paths across bank-specific schemas. An LLM selected among those paths while a shared PostgreSQL engine aggregated results to prevent double-counting loans.
- Built nationwide lending maps and CSV exports for **Community Reinvestment Act** reviews. Enriched Census TIGER tracts with income data and served MBTiles from S3 to map loans within bank assessment areas.

### OMERS — Full-Stack (2024) and Back-End (2023) Software Engineer Intern (Sep 2024 – Dec 2024 | Jan 2023 – Apr 2023)

Toronto, ON

- Built dashboard components and APIs for members to view upcoming pension payments and benefit election options.
- Developed **Spring Boot APIs** to validate pension elections and sync records during an Oracle-to-PostgreSQL migration.

### Interac Corp. — Back-End Software Developer Intern (Jan 2024 – Apr 2024)

Toronto, ON

- Raised test coverage from **40% to 80%** across four payment services and helped implement role-based access for KONEK.

## PROJECTS

### Compozor | Founder & CTO, AI agents for professional firms | [compozor.com](https://compozor.com) (Jul 2026 – Present)

- Built a **multi-tenant AI platform** in Python and launched a pilot with an accounting firm. Agents track document requests across Gmail and Outlook and turn staff instructions and example files into reusable reporting workflows.
- Implemented a **PostgreSQL job queue** with expiring leases and checkpoints for crash recovery. Combined automated source checks with independent model review to detect and repair errors in workbooks and reports.
- Combined vector and keyword search to answer staff questions with citations. Developed regression suites for **91 email scenarios and 12 workflows** using deterministic checks, model graders and replay.

### Mirch | Solo developer, dish recommendations and social dining | [mirch.app](https://mirch.app) (Sep 2025 – Present)

- Launched an iOS app that reached **131 monthly active users in six weeks**. Turned menu photos into ranked dish recommendations using 512-dimensional embeddings, pgvector and diners’ ratings, likes and skips.
- Simulated 12 weeks of activity for 24 diners. In a separate test on 131 held-out ratings, the recommender ranked the rated dish in the top three **47% of the time** versus 27% for popularity alone.

## EDUCATION

### University of Waterloo | Honours Bachelor of Computer Science (2026)

### Wilfrid Laurier University | Honours BBA, President's Gold Scholarship (double degree) (2026)

## SKILLS

  - **Languages** | Python, TypeScript, JavaScript, SQL, Java, C++
  - **Applied AI** | OpenAI Responses API, LLM agents, tool calling, RAG, model evaluation, multimodal AI, recommender systems
  - **Frameworks & Libraries** | FastAPI, SQLAlchemy, React, Next.js, tRPC, Spring Boot, Capacitor, pytest
  - **Data & Infrastructure** | PostgreSQL, pgvector, Supabase, Docker, AWS S3, Helm, GitHub Actions
