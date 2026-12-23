# Omar Soliman

[linkedin](https://www.linkedin.com/in/omar-soliman-662939283/) | [github.com/KingSolima](https://github.com/KingSolima)

## Education

### Western University — B.S. in Computer Science, Dean's Honour List (Expected May 2028)

London, Ontario

## Experience

### Gestalt Communications — AI Engineer Intern (July 2026 – Present)

Oakville, Ontario

- Built a pipeline that collects United Nations procurement notices and contract awards and flags the bidding opportunities that fit Gestalt's services; backfilled **280k+ records** through a rate limited PostgreSQL job queue.
- Added document search: extracts text from tender PDFs and Word files (with **OCR** for scanned pages), chunks it, and stores **Vertex AI embeddings in pgvector** so documents can be searched by meaning.
- Made it safe to fail: workers claim jobs on **leases** so a crashed worker's job is picked up again, and **checkpoints** let failed runs resume where they stopped.
- Deployed on GCP with **Terraform** (Cloud Run Jobs, Cloud SQL, Cloud Storage, Secret Manager, alerts), with CI running PostgreSQL integration tests, lint, and type checks.

### Swish Solar — Software Engineer Intern (Sept. 2025 – May 2026)

Waterloo, Ontario

- **Sole engineer** on a Python tool that turns raw solar farm sensor and weather data into monthly performance and data quality PDF reports, replacing manual reporting.
- Detected underperforming equipment with **Isolation Forest** on efficiency based features instead of raw power, so normal sunrise and sunset dips stopped setting off false alarms.
- Labelled each fault by type and severity with a recommended fix, and grouped daylight stretches of zero output into single **outage events** so operators see what to act on first.

## Projects

### [Agent Firewall](https://github.com/Kingsolima/Agent-Firewall) — Python, FastAPI, MCP, Claude API

- Owned the **FastAPI decision engine** of a security proxy that stops AI agents from being hijacked by **prompt injection**, allowing, holding for review, or blocking every tool call.
- Checked each action against the user's original request, combining pattern matching with Claude scoring returned as Pydantic validated JSON; calls are blocked if the engine is down.
- Ran checks in parallel with **asyncio** under per stage timeouts, and moved session state into Postgres after container restarts were wiping it.
- Caught **87% of attacks vs. 50%** for a pattern matching baseline at a similar false alarm rate (12% vs. 13%) across 504 test calls.

### [Microbiome IBD Classifier](https://github.com/KingSolima/microbiome-disease-predictor) — Python, scikit-learn, XGBoost, FastAPI, React

- Built XGBoost and random forest models to tell **Crohn's disease from ulcerative colitis** using gut microbiome data (2,105 samples, 2,893 bacterial species).
- Found an early 0.91 ROC-AUC was inflated because the same studies appeared in training and test data; rebuilt the evaluation so each study stayed on one side, giving an **honest 0.64**.

### SMS/MMS Campaign Tool

Python, SQLite, Twilio

- Built and run a command line tool that sends picture message outreach for a municipal mayoral campaign; sends can be stopped and restarted mid wave without **texting anyone twice**.
- Sent **25k+ text messages** (MMS) across six waves for voter outreach and volunteer recruiting, tracking real carrier delivery and handling STOP/START opt-outs automatically.

## Technical Skills

- **Languages**: Python, SQL, Java, C++, JavaScript, Bash
**Frameworks & Libraries**: FastAPI, React, Pydantic, asyncio, Playwright, pandas, NumPy, seaborn
**AI & Machine Learning**: Claude API, Vertex AI Embeddings, Google Document AI, scikit-learn
**Cloud & Tools**: GCP, PostgreSQL, MySQL, pgvector, Supabase, Terraform, Docker, Git, GitHub Actions, Linux
