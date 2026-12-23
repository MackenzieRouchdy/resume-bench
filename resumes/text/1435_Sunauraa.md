# Son Dao

[github.com/Sunauraa](https://github.com/Sunauraa)

## Education

### Stony Brook University — Bachelor of Science in Computer Science and Mathematics (Expected May 2029)

Stony Brook, NY

- **GPA:** **3.9/4.0**, Dean's List; Global Excellence Scholarship (**$6K per year**)
- **Relevant Coursework:** Data Structures & Algorithms, OOP, Discrete Math, Linear Algebra, Probability & Statistics, Data Science

## Experience

### SCIRE Lab — Research Assistant (September 2025 – Present)

Stony Brook, NY

- Outperformed task-adaptive pretraining baselines by **0.9 average F1** across **8 benchmarks** in 4 domains, including **+4.8 F1** on a 515-example task, by designing a Masked Context Modeling (MCM) pretraining objective for RoBERTa
- Improved zero-shot dense retrieval by **6.0 NDCG@10** (**+24%** relative) over the public DPR checkpoint across **14 BEIR datasets**, by initializing DPR retrievers from MCM encoders and benchmarking against a baseline trained on identical data
- Scaled self-supervised pretraining from **110M to 3.5B parameters** (BERT, RoBERTa, DeBERTa, XLM-R) on multi-GPU A100/H100 clusters, by implementing DDP/FSDP, mixed precision, and dynamic masking in PyTorch
- Raised relation-classification F1 by **1.9 points** over the baseline, by building an error-diagnosis toolkit (t-SNE, leave-one-token-out attribution, spectral rank analysis) and using its findings to design span-aware and NER-based masking strategies
- Ran **hundreds of multi-seed finetuning jobs** unattended across GLUE, AdvGLUE, and BEIR, by building reproducible eval pipelines and a memory-aware GPU scheduler

## Projects

### DSA Visualizer | [GitHub](https://github.com/Sunauraa/sbucsvisualizer) | [Website](https://sbu-dsa-visualizer.vercel.app) — Author (July 2026 – Present)

Stony Brook, NY

- Grew an interactive DSA platform to **100+ Stony Brook students** via adoption in CSE 214, with **8 modules** animating each operation alongside its code
- Let students step through their own Java in the browser, **matching real JVM output** on every starter program, by building a **custom Java interpreter** in a Web Worker that records each execution step
- Turned watching into practice with auto-generated "what happens next?" quizzes and **200+ LeetCode problems** mapped to concepts
- Synced progress and step-pinned notes across devices at **$0/month** by building local-first Google sign-in on Supabase with row-level security and a daily job that revives the paused free-tier database
- Made the site work offline with content-hashed immutable caching and a service worker, verified by a **970+ check** browser test suite

### Soren: Somewhat Obsessive Recruiting Engine, Nonstop | [GitHub](https://github.com/Sunauraa/Soren) | [Demo](https://sunauraa.github.io/Soren/) — Author (October – November 2026)

Stony Brook, NY

- Caught job postings within hours of publication, which web search misses (**0 of 94** search results were under 24 h old), by having Soren use Claude Code to search for hiring companies by role, then read their job boards daily without an LLM across **9 platforms** (**132 companies in 49 s**)
- Cut Claude Code's cost per job application **3×** (**$0.30 to $0.09**, **53 to 8 turns**) vs Playwright MCP with every scored field correct, by giving it Soren's browser, which pre-fills everything needing no judgement and shows Claude only the fields left; with a local 32B model as the brain, **16 of 33** fully correct applications vs **0 of 33**
- Made a **14B web agent beat a tuned 32B one** on 42 unseen real forms (**31 vs 24** handled correctly) and cut hidden-field data theft from **17 of 23 forms to 1**, in the research behind Soren, by routing routine form steps to small, bounded LLM calls checked in code
- Matched a 32B LLM at picking the safe button on pop-ups (**94.4%** vs 91.3% right when answering) at **47.5 ms** on one CPU thread, by training **two 434K-parameter** byte-level Transformers that now handle Soren's pop-ups

## Awards

### Microsoft Aspire Lead Finalist | [GitHub](https://github.com/Sunauraa/lead-aspire) | [Demo](https://drive.google.com/file/d/1Kjr9d2JY9eK7Efpf5E1aPF1L3xBh3QcI/view?usp=sharing) — Microsoft (October 2026)

Manhattan, NY

- Selected as a finalist (**top 1.7%** of 1,000+ applicants) to work as a Microsoft Cloud & AI Specialist for a day on a real customer challenge
- Built **DataScout**, an AI data-discovery tool for **Mastercard** deal teams that replaces manual data requests with one search that ranks matching data across internal, partner, and public sources and drafts access requests
- Developed with React, FastAPI, and Azure AI (Foundry, AI Search), with sensitivity-based access rules and **608 automated tests**, after interviewing a Mastercard employee to define the problem

### ICPC Greater New York Regional | [Profile](https://icpc.global/ICPCID/C5TXWKPXJ2PU) — Honorable Mention (2025)

### LeetCode Weekly Contests | [Profile](https://leetcode.com/u/SonySonySony/) — Rating 1690, top 15% of contestants (2025 – Present)

## Skills

- **Languages:** Python, C++, SQL, Bash, JavaScript, HTML/CSS **Tools:** PyTorch, scikit-learn, pandas, NumPy, Git, Jupyter
- **ML Techniques:** Self-Supervised Pretraining, Representation Learning, Dense Retrieval, Retrieval-Augmented Generation
