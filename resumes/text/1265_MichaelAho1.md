# Michael Aho

Leesburg, VA | [LinkedIn](https://www.linkedin.com/in/michael-a-aho/) | [Portfolio](https://michaelaho1.github.io/Portfolio/) | [GitHub](https://github.com/MichaelAho1)

## EDUCATION

### James Madison University — Harrisonburg, VA (Expected December 2026)

Bachelor of Science, Computer Science

- Honors & Activities: Dean's List (Fall 2024, Spring 2025); Theta Tau Professional Engineering Fraternity

## WORK EXPERIENCE

### ILS — Software Engineer Intern (Part-time) (December 2025 - Present)

Reston, VA

- Architected and developed a Go/Elasticsearch distributed backend for an enterprise search platform with REST APIs and scalable ingestion pipelines, enabling clients to search 1M+ document datasets with sub-second latency
- Optimized Elasticsearch ingestion via Bulk API batching, achieving a 17x throughput gain (866 to 15,000+ docs/sec)
- Built an async Go REST API for bulk CSV crawl creation, cutting setup for 1K+ crawls by 50x (hours to minutes)
- Preserved searchability across 6 ingestion failure types by indexing S3/SQS event metadata into Elasticsearch

### Capital One — Software Engineer Intern (June 2026 - August 2026)

Richmond, VA

- Built the transactions AWS Lambda service using Python/TypeScript powering Eno, an AI assistant for 5M+ users
- Migrated payments MCP tooling across 5 repos to TypeScript, removing Python dependency conflicts for 3 teams
- Automated Lambda deployment rollbacks using Integrity and CodeDeploy canaries, cutting MTTR to 5 minutes
- Built an NPI/PII masking layer across 6 Lambdas to redact sensitive financial identifiers, screening 180K logs/week

### Cross Screen Media — Software Engineer Intern (May 2025 - August 2025)

Alexandria, VA

- Developed full-stack features for ScreenSolveV2, an analytics platform, using React/TypeScript and Django/Python, including a filtering tool that supports 300+ attributes, improving audience targeting for 1,500+ ad campaigns
- Engineered a Python/SQL data pipeline, preventing data handling errors across 75+ audience attributes
- Migrated 15 TypeScript end-to-end test suites from Cypress to RainforestQA, enabling parallel test execution, reducing total test runtime by 68% (from 25 to 8 minutes)

## PROJECTS

### FitCheck — Python, Claude API, LaTeX, YAML (August 2026 - Present)

[Source Code](https://github.com/MichaelAho1/Resume_Tailorer)

- Prevented fabricated content through 16 validation rules (source citation, metric preservation, 70% token overlap floor), replacing an LLM self-check that falsely rejected 40% of valid edits
- Cut token cost by 75% with a sparse-diff output format and model routing (Opus for planning, Sonnet for edits)
- Built a closed-loop generation cycle that grounds the model in a real compiler, parsing pdflatex page counts to re-prompt with a quantified trim target until output converges within 3 iterations

### QuickMarketz — AWS (EC2, Route53, RDS), Docker, React/JavaScript, Django/Python, PostgreSQL (April 2025 - December 2025)

[Source Code](https://github.com/MichaelAho1/QuickMarkets)

- Led a team of 3 in building an accelerated stock market simulator (5 simulated minutes = 1 trading day)
- Developed a stock pricing algorithm with Django/Python using Geometric Brownian Motion, trend modeling, and mean reversion logic, generating realistic price updates for 200+ stocks - tested accuracy with PyTest
- Deployed and developed a Python timer microservice on an AWS EC2 instance, driving end-of-day price generation

## SKILLS

- **Programming Languages**: Python, TypeScript, Go, JavaScript, Java, SQL
**Frameworks & Libraries**: Django, React, Redux, NumPy, Pandas
**Cloud & Tools**: AWS (Lambda, EC2, RDS, S3, SQS, Route53), Docker, Linux, REST APIs
**Testing & Databases**: PyTest, JUnit, MySQL, PostgreSQL, Elasticsearch
