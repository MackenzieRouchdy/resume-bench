# Sai Rithwik Reddy Chirra

## Summary

ML engineer and published researcher (AAAI 2026) completing an M.S. in Computer Science at Arizona State (May 2027). I build models and the production software around them: LLM evaluation tooling, explainable NLP and forecasting.

## Contact

- Tempe, AZ

### sairithwikreddy.vercel.app

**Href:** https://sairithwikreddy.vercel.app

### linkedin.com/in/sairithwikreddy

**Href:** https://www.linkedin.com/in/sairithwikreddy

### github.com/imrithwik1908

**Href:** https://github.com/imrithwik1908

## Education

### Arizona State University — Master of Science, Computer Science

**Place:** Tempe, AZ

**When:** 2025 – May 2027 (expected)

**Gpa:** GPA 4.22 / 4.00

**Detail:** Coursework: Data Mining, Data Visualization, Distributed Database Systems

### Indian Institute of Information Technology, Dharwad — Bachelor of Technology, Computer Science

**Place:** Dharwad, India

**When:** 2021 – May 2025

**Gpa:** GPA 8.94 / 10

**Detail:** Coursework: Data Analytics, Artificial Intelligence, Operating Systems

## Experience

### Data Science Associate

**Org:** Blackcoffer

**Place:** India

**When:** Dec 2024 – May 2025

- Improved forecast accuracy by 18% over the prior method (82% overall) by building and validating time-series models in Python on a 40K+ record retail customer-trajectory dataset.
- Reduced the mean daily error of digital ad-revenue forecasts to $142 by identifying 3 hidden patterns in user-behavior data, enabling 15% more efficient marketing budget allocation.

### Summer Research Intern, AI/ML

**Org:** Indian Institute of Technology Indore

**Place:** Indore, India

**When:** Apr 2024 – Nov 2024

- Co-developed X-MuTeST, explainable hate-speech detection for English, Hindi and Telugu on a 16,830-post benchmark with word-level human rationales, reaching 88.8%, 87.5% and 86.0% accuracy; published at AAAI 2026.
- Trained MuRIL and XLM-R with two-stage attention supervision (human rationales, then an n-gram perturbation probe merged with LLaMA 3.1 rationales); evaluated explanations with Token-F1, IOU-F1, comprehensiveness and sufficiency.
- Reduced model inference latency by 20% through iterative pipeline improvements and documented model design and deployment in technical reports.

### Full Stack Developer Intern

**Org:** CodeAlpha

**Place:** Remote

**When:** Jun 2023 – Jul 2023

- Built responsive web pages and a Node.js / EJS application.

## Projects

### AgentGuard

**What:** Regression testing and release gate for LLM applications

**Stack:** Python, FastAPI, PostgreSQL, Redis/ARQ, Next.js, Docker

**When:** 2026

**Href:** https://github.com/imrithwik1908/AgentGuard

- Built and deployed an end-to-end platform that records LLM, RAG and agent runs through a fail-open Python SDK, grades them with 13 evaluators (9 rule-based, 4 LLM-judge) and returns PASS, BLOCK or REVIEW to CI with stated reasons.
- Designed atomic trace ingestion (validation, redaction, one transaction) and asynchronous evaluation on Redis/ARQ workers with SKIP LOCKED job claiming and stuck-job recovery.
- Replaced average-score comparison with per-case pairing, surfacing 2 regressions in the demo release despite most checks passing; covered by PostgreSQL integration tests across 8 test modules.

### Tensor Fusion Network

**What:** Multimodal sentiment analysis

**Stack:** PyTorch, CMU-MOSI, MultiBench

**When:** 2024

**Href:** https://github.com/imrithwik1908/Tensor-Fusion-Network

- Fused face, voice and text through an outer product of 1-augmented embeddings (140,481 interaction features) that keeps unimodal and bimodal signals.
- Reached 70.4% accuracy and 0.709 F1 on a balanced binary test set (50% chance) and 1.10 MAE on -3 to +3 sentiment regression.

### Course Catalog

**What:** Role-based course registration

**Stack:** Node.js, Express, MongoDB, EJS, Google OAuth

**When:** 2024

**Href:** https://github.com/imrithwik1908/course_catalog

- Built a server-rendered app where Google sign-in assigns student or professor roles from the institutional email; 10 Express routes, 3 Mongoose models, session cart.

## Publication

### X-MuTeST: A Multilingual Benchmark for Explainable Hate Speech Detection and a Novel LLM-Consulted Explanation Framework

**Venue:** Proceedings of the AAAI Conference on Artificial Intelligence, 40(46), 2026

**Authors:** Co-author (4th of 6)

**Href:** https://doi.org/10.1609/aaai.v40i46.41261

## Skills

- **Languages:** Python, SQL, TypeScript, JavaScript, C++
- **ML and data:** PyTorch, Hugging Face Transformers, scikit-learn, NLP, LLM evaluation, explainable AI, multimodal learning, time-series forecasting
- **Systems and tools:** FastAPI, Flask, Node.js, PostgreSQL, Redis, MongoDB, Neo4j, Docker, Git, Jenkins, AWS, GCP, Next.js
