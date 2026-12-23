# Kanit Mann

**Associate Forward Deployed Engineer** | Princeton, NJ | [kanitmann.com](https://kanitmann.com) | [github.com/kanitmann01](https://github.com/kanitmann01) | [linkedin.com/in/kanitmann](https://linkedin.com/in/kanitmann)

## EXECUTIVE SUMMARY

Associate Forward Deployed Engineer at Momentuum Blue, building AI systems for enterprise clients: multi-agent platforms and the MCP servers that let agents act on client systems. MS in Data Science (University of Arizona, May 2026) with 2.5 years building production cloud and data systems: phishing detection at about 96% accuracy on an evaluation set, and a migration of 2,000+ live servers from on-prem to GCP that cut infrastructure cost by an estimated 30% at a 99.9% uptime SLA.

## AI-LINKED TECHNICAL SKILLS

**Languages & Engineering:** Python, TypeScript, C++, SQL, Django, mypy, Ruff, Node.js, JavaScript, REST APIs, Linux, Unix, VMware

**AI / ML Frameworks:** TensorFlow, PyTorch, Hugging Face Transformers, CrewAI, LangChain, LLM APIs, RAG (retrieval-augmented generation) with vector search, BERT, FastText, XGBoost, LightGBM

**Data, Cloud & MLOps:** AWS, Azure, GCP, Docker, PostgreSQL, Snowflake, Spark, Kafka, dbt, Tableau

**AI-Native Delivery:** AI coding agents (Cursor, Claude Code, ZCode), Personalized AI Harness (Hermes), LLM application deployment

## AI EXPERTISE

**LLM & Agentic Systems:** MCP; RAG pipelines (local Ollama + pgvector; enterprise RAG / hybrid retrieval); multi-agent systems (CrewAI); human approval gates on sensitive actions; audit logs of every tool call.

**Evaluation & Trust:** Accuracy reported on held-out data, separate from operating scale; evaluation spans architecture, data pipelines, backend services, and agent systems.

**Adaptation & Efficiency:** Adaptive between layers as the work needs: cloud, ML models, and database design.

## PROFESSIONAL EXPERIENCE

### Momentuum Blue — Associate Forward Deployed Engineer (08/2026 – Present)

Enterprise AI delivery · Hi-Tech, cross-industry enterprise AI

*Client need:* Enterprise clients need production AI with provable cost, latency, and business value, not demo-grade prototypes.

- Build MCP servers that connect agents to client systems and multi-agent orchestration frameworks clients run in production, with the model and data store behind thin adapters that swap without a rewrite.
- Pair prompt caching with models served locally on Ollama to cut inference cost and keep client data inside the client network.
- Log every agent tool call for audit and require human approval before sensitive actions.
- Wrote a golden test set and a CI gate that blocks agent releases when pass rates drop.
- Walk client teams through designs with a one-page flowchart and state cost and latency tradeoffs in plain terms.
**AI / Technical Architecture:** MCP servers; LLM APIs with prompt caching; local LLM serving on Ollama with fallback; multi-agent orchestration frameworks; tool-call audit logging; adapter interfaces for model and data-store portability

**Outcome / Evidence:** Excellent standing with leadership, evident in internal evaluations

### NetSTAR Global Inc. — Machine Learning Engineer (01/2026 – 05/2026)

Automated threat intelligence platform · Cybersecurity (Hi-Tech)

*Client need:* Client security teams needed automated detection of deceptive URLs and brand spoofing, including zero-day phishing.

- Built a hybrid phishing detector combining FastText, an XGBoost/LightGBM ensemble, and distance-based rules to catch lookalike brand domains that signature-based tools miss.
- Ran the detector in Docker and streamed results to a live Power BI dashboard for client security teams.
**AI / Technical Architecture:** FastText; XGBoost and LightGBM; SQL at billion-record scale; REST API integration; Docker; Power BI

**Evidence:** Detected zero-day phishing at about 96% in evaluation; cut manual investigation work for client security teams

**Artifacts / References:** [github.com/kanitmann01/capstone](https://github.com/kanitmann01/capstone)

### Ericsson — Engineer (02/2023 – 12/2024)

On-premises to GCP cloud migration · Telecom (Hi-Tech, cloud infrastructure)

*Client need:* Move a large production estate to GCP without breaching uptime SLAs while cutting run cost.

- Led the migration of 2,000+ live Citrix VDA/VDI servers from on-prem to GCP, delivered ahead of schedule while maintaining a 99.9% uptime SLA.
- Cut run cost with a cloud cost optimization policy built on committed use discounts (CUD).
- Automated database and IAM workflows across the infra, cutting maintenance time by 40% and increasing team efficiency by 20%.
- Tuned Google Cloud DNS to lower network latency and reduce network-related tickets.
**Technical Architecture:** GCP; Citrix virtualization; DNS; Bash scripting; database automation tooling

**Outcome / Evidence:** Infrastructure cost cut an estimated 30% while holding a 99.9% uptime SLA

**Artifacts / References:** Internal; not shareable

## SELECTED AI PROJECTS

4**Fake Brand Login Page Detection** *— MS Capstone* | Python, FastAPI

Built a dataset-first detector for fake brand login pages, extending the NetSTAR threat-intelligence work, and shipped it as a standalone, deployable FastAPI service.

**Code:** [github.com/kanitmann01/capstone](https://github.com/kanitmann01/capstone)

4**MindMirror** *— Personal Project* | Next.js 15, TypeScript, Firebase

Self-discovery platform that maintains a living personality profile: Big Five/OCEAN scores updated by Bayesian inference from logged media, moods, and cognitive games (dual n-back, Stroop). AI insights through the Gemini API and a 3D force-directed mind map.

**Live:** [mind-mirror-ashy.vercel.app](https://mind-mirror-ashy.vercel.app) | Code: [github.com/kanitmann01/MindMirror](https://github.com/kanitmann01/MindMirror)

5**Unified Bharat Policy Lakehouse** | Apache Spark 3.5, PySpark, Iceberg, MinIO, Docker Compose

*Team Data-Engineering Project*

Integrates five Indian government datasets (CSR spending, groundwater quality, education institutions, plus reference data) into a medallion lakehouse: 245,965 rows in bronze, cleaned tables in silver, and a unified state-year gold panel feeding panel regressions and cluster analysis.

**Code:** [github.com/kanitmann01/unified-bharat](https://github.com/kanitmann01/unified-bharat)

4**Employee Transfer Dashboard** *— Data Science Intern, Tata Power* | SQL

Analyzed records of 400+ employees, designed the database schema, and built the transfer dashboard. Projected impact on 1,000+ employees pan-India. The paperwork time fell from 2 weeks to under 4 hours. Internal project.

## EDUCATION

**University of Arizona** *— MS, Data Science* | **May 2026**

**Vellore Institute of Technology** *— BTech, Computer Science* | **2023**

## INDUSTRY CERTIFICATIONS (ALL EARNED 2026)

- Claude Certified Developer - Foundations | Anthropic
- AWS Partner: Forward Deployed Engineer (FDE) - Validated | AWS
- AWS Certified Generative AI Developer - Professional | AIP-C01 | AWS
- Claude Certified Architect - Professional | Anthropic
- SpaceXSI Partner Network Accreditation: Forward Deployed Engineer | SpaceXSI
- AWS Partner: Forward Deployed Engineer (FDE) - Advanced | AWS
- SpaceX Super Intelligence Technical Architect Accreditation | SpaceXSI
- AWS Certified CloudOps Engineer - Associate | SOA-C03 | AWS

## FDE READINESS & ADDITIONAL INFORMATION

**Client & Communication:** Architected GCP cost-saving and automation plans and presented them to leadership; approval reduced cloud cost by 30% and team load by 20%.

**Domain & Delivery:** Enterprise cloud, cybersecurity, telecom.

**Technical Footprint:** GitHub: [github.com/kanitmann01](https://github.com/kanitmann01) | LinkedIn: [linkedin.com/in/kanitmann](https://linkedin.com/in/kanitmann) | Portfolio: [kanitmann.com](https://kanitmann.com)
