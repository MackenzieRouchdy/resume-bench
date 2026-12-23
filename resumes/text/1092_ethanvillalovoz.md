# Ethan Villalovoz

[LinkedIn](https://www.linkedin.com/in/ethanvillalovoz/) | [GitHub](https://github.com/ethanvillalovoz) | [ethanvillalovoz.com](https://ethanvillalovoz.com/)

## Education

### -7pt — Georgia Institute of Technology (Expected May 2028)

Atlanta, GA | Master of Science in Computer Science (Computational Perception & Robotics) | GPA: 4.0/4.0

### -4.3pt — Washington State University (Aug 2021 – May 2025)

Pullman, WA | Bachelor of Science in Computer Science, Minor in Mathematics | GPA: 3.94/4.0

## Experience

### -7pt — Microsoft (May 2026 – Jul 2026)

Redmond, WA | Software Engineer Intern

- Built and deployed a **C#/.NET agent prototype** on Azure AI Foundry to investigate financial-close blockers through natural-language queries, correlating records from two GraphQL APIs in code; validated in Test/UAT.
- Built a Python/PowerShell harness comparing 7 Azure OpenAI models on 36 tool-routing questions; cut measured **inference cost ~30×** at equivalent routing quality with a smaller model, a narrower tool set, and refined instructions.
- Increased **agent throughput ~22×**, from 0.5 to 11 requests/second, in load tests by tracing throttling to undersized Azure OpenAI capacity and resizing the model deployment; observed no throttling failures.
- Resolved 22 security findings across two production repositories; **hardened four C# file endpoints** with layered path and permission checks against unauthorized access, backed by 67 targeted tests.

### -7pt — Washington State University (Jan 2024 – May 2025)

Pullman, WA | Undergraduate Research Assistant

- Built a Python evaluation pipeline that **executed LLM-generated programs against functional-correctness tests** across 164 HumanEval+ tasks and 3 code-generation models.
- Ran [BODE-GEN](https://arxiv.org/abs/2512.15076) Bayesian prompt-search experiments, using **Gaussian processes** to guide a 256-dimensional embedding search and an auxiliary LLM to convert candidate embeddings into text prompts.
- Evaluated BODE-GEN over 5 random seeds, using test results to guide prompt optimization and measuring **11–16 percentage-point gains over the OPRO baseline** in the share of tasks fully solved across 3 LLMs.

### -7pt — Carnegie Mellon University (Jun 2024 – Aug 2024)

Pittsburgh, PA | Robotics Institute Summer Scholar

- Built a Python **reward-learning simulation for dishwasher loading**, using Bayesian updates over 12 candidate hierarchical decision trees to infer human placement preferences from state corrections.
- Implemented questions about object type, color, and material that raised belief in the true model from ~20% after correction to ~50% after clarification, ranking it highest after the first object in a simulated rollout.

### -7pt — Google (May 2023 – Aug 2023)

Sunnyvale, CA | Software Engineering Intern (STEP)

- Developed 5 **C++/SQL jobs** to collect pending-queue statistics from an internal database, giving engineering teams data to inform CPU-cost optimization.
- Used incremental job sampling to expand statistics collection from 1% to 100% of the target dataset, completing collection within **4 hours, 66% below expected runtime**.
- Built HTML dashboard features with SQL-like queries so internal teams could view job results in dynamic graphs and monitor live pending-queue statistics.

## Selected Publications

### -4.3pt — [Social Triangles and Aggressive Lines: Multi-Robot Formations Impact Navigation and Approach](https://ethanvillalovoz.com/data/research/2023_OSU_Social_Triangles_and_Aggressive_Lines/2023_IROS_Social_Triangles_Agressive_Lines_bacula.pdf)

A. Bacula, E. Villalovoz, D. Flynn, A. Mehta, H. Knight. | IEEE/RSJ IROS, 2023

## Projects

### [RAG Application Using Knowledge Graph and Vector Search](https://github.com/mollyiverson/ACME10-HE-RAGApp) | Python, React, FastAPI, FAISS

- Co-developed a RAG question-answering system with SentenceTransformers embeddings and FAISS semantic search over 769,770 Wikipedia/PDF text records, adding retrieved text and DBpedia context to GPT-4o-mini prompts.

## Technical Skills

- **Languages**: Python, C++, TypeScript, JavaScript, SQL, Go, Java, Rust, C#, CUDA C++, C, Bash
**Frameworks/Libraries**: PyTorch, Hugging Face Transformers, JAX, React, Next.js, FastAPI, Ray, OpenCV, ROS 2
**Tools/Platforms**: Linux, Docker, Kubernetes, Azure, AWS, Terraform, GitHub Actions, PostgreSQL, MLflow, MuJoCo
