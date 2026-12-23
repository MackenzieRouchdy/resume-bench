# Frank Hou

[linkedin.com/in/yufanhou](https://linkedin.com/in/yufanhou) | [github.com/frankhou42](https://github.com/frankhou42) | [frankhou42.github.io](https://frankhou42.github.io/)

## Education

### University of Texas at Austin | B.S. Computer Science, GPA: 3.7/4.0 (Expected May 2027)

- Coursework: Machine Learning, Algorithms, Data Structures, Operating Systems, Computer Architecture, Linear Algebra

## Experience

### Amazon | Software Engineering Intern, Shipping (May 2026 – Present)

- Re-architected a **large-scale distributed** read path off live **DynamoDB** onto versioned **S3** snapshots, removing a hot dependency from a low-latency, high-traffic serving system
- Cut **p90/p99/p99.9** latency **~50%** via lock-free **multithreading** (**AtomicReference**) and a multi-tier cache (**Caffeine**, **Redis**, on-disk), with stale-data fallback for graceful degradation
- Built **big-data** **ETL** pipelines in **Apache Spark** / **PySpark** (**AWS Glue**, **Hadoop** S3A) processing millions of records every **30 min**, publishing read-optimized snapshots to **S3**
- Shipped to production behind a **Weblab** **A/B** experiment with **shadow** and **smoke** testing and **CI/CD** across **20 prod stages**, analyzing performance and reliability before dial-up

### Scale AI | GenAI / AI Safety Evaluation Intern (May 2025 – May 2026)

- Built an **end-to-end** **ML** evaluation stack—data pipelines, **APIs**, and a user-facing platform (**React**, **TypeScript**, **Flask**, **AWS**, **Docker**)—running **10k+** weekly **LLM** evaluations
- Created prompts, reference solutions, and rubrics for **120+** Olympiad-level coding tasks, improving reliability and consistency of **LLM** model evaluation across reviewers
- Built deterministic **Python** test suites with **1,200+** unit, edge, and regression cases, whose graded benchmarks measured and improved frontier-model quality

### Machine Intelligence Through Decision-Making Lab | Research Assistant (Fall 2025 – Present)

- Extended VIP and DERAIL offline **RL** frameworks in **PyTorch** to analyze **100k+** trajectories for model-based planning and value-function ranking research
- Benchmarked learned value functions across 6 settings and built diagnostics for **50+** runs, exposing score collapse, high-variance rankings, and reward-alignment failures

## Projects

### Wildlife Strike Prediction | ML Classification Pipeline | Python, PyTorch, XGBoost (Spring 2026)

- Built an end-to-end **ML** pipeline on **307K+** records, engineering **55** raw columns into **235** features via text mining, cyclical temporal encoding, and leakage-safe out-of-fold target encoding
- Stacked **8** models—**XGBoost**, **LightGBM**, **CatBoost**, a **GPU** **PyTorch** MLP—with a K-fold meta-learner, reaching **0.945 ROC-AUC** on a severe **6%** minority class via class-weighting and threshold tuning

### MoodScribe | Full-Stack AI Application | PyTorch, React, Flask, TypeScript (Fall 2025)

- Built a full-stack **AI** application connecting a **PyTorch** model to a user-facing interface via **React** onboarding and **Flask** inference **APIs**, serving **100+** users and **2,000+** messages
- Reduced fine-tuning memory usage by **70%** using **LoRA** adapters, **FlashAttention**, and **Unsloth**, improving output quality by **22%**

### Tree | Local LLM Infrastructure | Swift, Ollama, LangChain (Fall 2025 – Spring 2026)

- Built a macOS **LLM** context system with **300+** saved branches and reusable context paths, integrating **Llama 3.2** via **Ollama** for private on-device inference

## Technical Skills

- **Languages:** Python, C/C++, Java, JavaScript, TypeScript, SQL, Scala, Swift
- **Systems:** Distributed Systems, Concurrency & Multithreading, Large-Scale System Design, Data Storage & Processing, Performance Tuning, Linux
- **ML/AI:** PyTorch, TensorFlow, Deep Learning, LLMs, GenAI, Model Evaluation, Feature Engineering, XGBoost, Offline RL
- **Cloud & Tools:** Apache Spark, PySpark, Hadoop, AWS, GCP, Kubernetes, Docker, CI/CD, REST APIs, Git, Testing & Debugging

## Leadership

### Machine Learning (CS363M) | Teaching Assistant (Fall 2025 – Present)

- Tutored students in **machine learning** concepts and **Python** implementation, building independent problem-solving habits

### Texas ACM | Chair of Internal Affairs (Fall 2023 – Present)

- Led operations for **10+** technical and recruiting events by coordinating logistics, speaker planning, and member engagement
