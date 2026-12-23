# Zikun Fu

Applied AI / ML Engineer | Oshawa, ON, Canada | [zikunfu.github.io](https://zikunfu.github.io/) | [linkedin.com/in/zikun-fu](https://www.linkedin.com/in/zikun-fu) | [github.com/ZikunFu](https://github.com/ZikunFu/)

## Summary

MSc Computer Science graduate who builds language model systems over structured data. My NLP research is published with a public benchmark dataset. I have also shipped a SQL analytics assistant with measured grounding and abstention behaviour, and run a production data migration for a university faculty.

## Skills

**Core:** Python, SQL, PyTorch, Hugging Face Transformers, scikit-learn, pandas, NumPy, DuckDB, pytest, Git
**Applied AI / NLP:** token classification, NER, embeddings, LM fine-tuning (T5, BERT, MiniLM), schema linking and grounding, dataset curation and annotation design, model evaluation and failure analysis, structured LLM outputs, guardrails and abstention
**Data / Backend:** REST API integration, ETL, data migration and validation, schema mapping, SQL AST validation (sqlglot), least-privilege data access, MySQL, SQLite, Docker Compose, Linux, DigitalOcean, Apache, automated TLS
**Also:** PHP, JavaScript/Chart.js, Kotlin, Bash, Claude and OpenAI-compatible APIs, prompt caching

## Experience

**Research Assistant**, *Ontario Tech University* | *May 2026 – Present*

- Sole developer of an analytics assistant over structured business data. Queries run through DuckDB behind a sqlglot SQL allowlist, every answer carries the SQL that produced it, and charts come from the query results rather than model output.
- Tested the assistant against a held-out answer key: every question it answered matched the database exactly, and for questions the data could not support it declined to answer instead of inventing figures.
- Built an automated client reporting pipeline aggregating six third-party data sources. Paid API calls need cost approval first, and regulated health claims go to a human reviewer.

**GREx Redevelopment Project Manager** | *Dec 2024 – Apr 2025*
*Frazer Faculty of Education, Ontario Tech University*

- Led the production migration of a research platform off a legacy Symfony/Laravel stack onto Dockerized LimeSurvey 6.x with MySQL. I owned the migration plan, data layer, and cutover.
- Wrote Python ETL against the LimeSurvey REST API to import 3,400+ multilingual records across 60+ research groups, with field-mapping and validation passes.
- Built PHP plugin modules and Chart.js dashboards; deployed on DigitalOcean behind an Apache reverse proxy with automated TLS.

**Teaching Assistant**, *Ontario Tech University* | *Jan 2024 – Apr 2026*

- TA every term from the start of my MSc through graduation, across compilers (Kotlin), scientific data analysis, programming workshops, and introductory CS and programming courses: lab support, grading, and consultation.
- Built an LLM assisted marking pipeline for handwritten assignments. It graded each question image against the model solution, flagged low confidence and poor legibility, and kept an audit trail; the human marker rescored flagged items. Prompt caching held model cost to about $0.15 per student.

## Projects

**DB-ER: Database Entity Recognition** | [ZikunFu/DBER](https://github.com/ZikunFu/DBER) | [Voice49/dber](https://huggingface.co/datasets/Voice49/dber) | *2024 – 2026*

- Formalized database entity recognition as token classification, grounding questions to tables, columns, and values. Co-created a 1,000 human benchmark and a 15,026 synthetic annotation pipeline using SQL AST parsing and integer linear programming.
- Trained a T5-Large tagger (80.8% F1); a MiniLM verifier with database access raised this to 93.2% F1. Released 16,126 rows under CC BY 4.0; published at IEEE IRI 2025.

**Hermes Clinic Analytics** | [ZikunFu/hermes-clinic-analytics](https://github.com/ZikunFu/hermes-clinic-analytics) | *2026*

- Python/DuckDB analytics assistant for simulated clinic data. A sqlglot allowlist and a presentation database kept physically separate from the hidden oracle tables constrain the model's data path; charts come from query results and each answer reports its SQL. Offline and bypass safety tests check those boundaries hold.

## Education & Publications

**MSc, Computer Science**, Ontario Tech University | *Jan 2024 – Apr 2026* | GPA: 4.24/4.3
**BSc (Hons), Computer Science** (Data Science), Ontario Tech University | *2019 – 2023* | GPA: 3.86/4.3
**Z. Fu**, C. Yang, K. Davoudi, K. Q. Pu. "Database Entity Recognition with Data Augmentation and Deep Learning." *IEEE IRI 2025*. [DOI 10.1109/IRI66576.2025.00071](https://doi.org/10.1109/IRI66576.2025.00071) | [MSc thesis](https://hdl.handle.net/10155/2082)
