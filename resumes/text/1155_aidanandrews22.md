# Aidan Andrews

[linkedin.com/in/aidanandrewss/](https://www.linkedin.com/in/aidanandrewss/) | [github.com/aidanandrews22](https://github.com/aidanandrews22) | [aidanandrews.info](https://aidanandrews.info)

## Education

### University of Illinois at Urbana-Champaign | James Scholar — B.S. Engineering Physics: AI/ML Focus, Minors in Computer Science and Math (Expected: May 2026, GPA: 3.9)

## Publications

### Can Transformers Perform Low-Level Control In-Context? — BAIR

### [Humanoid Manipulation with Vision-Language-Action Models](https://aidanandrews22.github.io/content/pdf/research/Aidan_Andrews_ECE398_Final_Report.pdf) — UIUC

## Research Experience

### AI Researcher – AIFARMS, NCSA, CDA – Prof. Vikram Adve — University of Illinois at Urbana-Champaign (Oct 2024 – Present)

On-Site

- Developing tools for LLM integration in production-scale chatbots, enhancing agentic workflows, which facilitated over 10,000 conversations and the efficient resolution of over 13,500 real-world problems.
- Researching knowledge graphs as a suplement or replacement for RAG.
- Building and researching agents, RFT, RAG, Reasoning, and pre/post training to advance AI capabilities in agriculture.
- Researching methods using VLMs, and Multi-Modal LLMs for agricultural applications.

### Robotics Researcher – KIMLAB — University of Illinois at Urbana-Champaign (Aug 2025 – Jan 2026)

On-Site

- Investigating embodied foundation models for Unitree G1 humanoid manipulation using vision-language-action models.
- Integrated GR00T N1.5 with Isaac Sim/Lab, implementing real-time streaming control and comprehensive state logging.
- Built ROS2 bridge architecture for SO-101 (single-arm) manipulator as diagnostic testbed for teleoperation workflows.
- Implementing hierarchical control: VLA-based upper-body manipulation with stabilization policies for balance.

### AI Researcher – BAIR – Prof. Gireeja Ranade — UC Berkeley AI Research Lab (Feb 2025 – Feb 2026)

Hybrid

- Conducted research on transformer-based control, applying in-context learning to stabilize nonlinear and unstable dynamical systems (cartpole, acrobot).
- Designed and implemented a GPT-2–based few-shot controller that learns control strategies without retraining.
- Demonstrated generalization to unseen dynamics without weight updates or explicit system identification.

## Teaching Experience

### Course Assistant & Project Manager – CS 124 — University of Illinois at Urbana-Champaign (Dec 2023 – May 2024)

On-Site

- Tutored students and led office hours for introductory computer science course.
- Mentored undergraduate teams through semester-long AI projects (Honors section).

## Industry & Engineering Experience

### Co-founder, CTO, Lead AI/ML Engineer – [AgAnswers.ai](https://aganswers.ai/) — Building the future of agriculture (May 2025 – Present)

Remote

- Architected and implemented a **flat agent runtime with dynamic delegation**, replacing a predefined multi-agent hierarchy that suffered from context siloing and brittle routing; the system spawns task-specific sub-agents at inference, removing the need to enumerate the full task space in code.
- Built and evaluated a **knowledge-graph retrieval path**. Identified that naive KG-backed search degraded answer quality versus vector-only recall in our setting; consolidated retrieval around a single vector store with **SQL→vector projection**, enabling unified semantic search over structured data and unstructured documents.
- Researched **KG-as-data-consolidation-layer** architecture to address schema unpredictability in an LLM-managed SQL database—using noun–verb taxonomies to provide an authoritative index over dynamically created tables and heterogeneous disparate sources.
- Implemented: React/Next.js frontend, Flask backend, Postgres db, object storage, document ingestion and chunking pipeline, RBAC, SMS/WhatsApp integration, user auth, and deployment infrastructure.

### AI Engineer – BrightTech AI & Qsystems AI — Built AI tools and CrewAI-based multi-agent orchestration for enterprise workflows (May 2025 – Aug 2025)

On-Site

- Architected and implemented CSV comparison agent system with intelligent schema detection, automated key column identification, and human-readable difference reporting.
- Built comprehensive contact intelligence pipeline processing 15+ standardized fields through two-stage agent architecture: signal collection and persona analysis.
- Developed 25+ specialized AI tools including BrightData integration, publication analysis, social media monitoring, and batch processing capabilities.
- Engineered CrewAI-based orchestration system with YAML configuration management, enabling scalable agent deployment (30-45 second per-contact processing latency).

### Founding AI/ML Engineer – Startup (NDA) — Novel RAG architectures and hybrid embedding classification for resource-constrained NLP (May 2024 – Aug 2024)

Remote

- Engineered advanced NLP systems, optimizing Retrieval-Augmented Generation (RAG) and intent classification.
- Designed a novel "wavular" RAG approach and hybrid embedding-based classification system.
- Applied vector space models, similarity metrics (cosine, Euclidean), and text representation methods.
- Managed large-scale NLP datasets with complex preprocessing for resource-constrained environments.

### Founder – [AAXIOM.org](https://www.aaxiom.org/) Startup Portfolio — NVRALONE ($10K/month peak), IlliniPlan (1k+ users), Voxed (Acquired May 2025) (March 2023 – Aug 2025)

## Projects

### [Climate Predict | Global Warming Calculator](https://www.aidanandrews.info/projects/climatepredict) | Rust, Regression Models

- Developed a multi regression model in Rust. The project comprises 3 regression models: linear regression, polynomial regression, and random forest regression (incomplete).
- Used public NASA datasets to predict temperature change given CO2 emmisions.

### [Devanagari Language Learning App](https://www.aidanandrews.info/projects/devanagari-web-app) | Python, Flask, TensorFlow, Keras, scikit-learn, Pandas, NumPy, Matplotlib

- Engineered a Convolutional Neural Network (CNN) to accurately recognize natural handwritten language.
- Enhanced model performance and accuracy through data preprocessing and augmentation techniques, ensuring robustness against diverse handwriting styles.
- Optimized training efficiency with back-propagation and gradient descent.

### [Voxed.ai | AI Powered Notebook](https://www.aidanandrews.info/projects/voxed) | Google Cloud Services, OpenAI API, Ubuntu, PyDub, Python

- Developed full-stack AI app that allows users to take notes, write code, and synthesize long form content via LLM interaction. LLM capable of code generation, direct note interaction, tool use, and file toggling via RAG pipeline.

### [Manim Video Agent | Worlds Most Accessible Tutor](https://github.com/aidanandrews22/manim-video-agent) | Python, LLM, Pydantic, In-Context Learning, RL Fine-Tuning

- Developed an audio/video agent that can solve any problem and explain it using beautiful animations. Handles tool batching and parallelization, recursive error correction, state caching/resurrection, and phonetic TTS mapping.

### [MinLLM | Ultra-Lightweight Workflow Framework](https://www.aidanandrews.info/projects/minllm) | Python, pip package

- A blazingly fast, zero-dependency framework for building directed graphs, LLM workflows, and agent systems. Written in roughly 100 lines while maintaining full expressiveness through operator overloading.

### [IlliniPlan.com | Student Course Scheduler and Degree Progress](https://www.aidanandrews.info/projects/illini-plan) | Postgres, React, Typescript, Tailwind

- Over 1k active users, over 10k course schedules created, and over 100k course recommendations.

### [Research Agent](https://github.com/aidanandrews22/Research-Agent) | Python, Langchain, LLM, RAG

### [IlliniSpots | UIUC Study Spot Finder (IOS App)](https://www.aidanandrews.info/projects/illini-spots) | Postgres, Firebase, Swift, React Native, Expo, Search

### [VoxAI | The Autonomous Learning Assistant](https://www.aidanandrews.info/projects/voxai) | Google Cloud Services, OpenAI API, Ubuntu, PyDub, Python

### [GuideMe | macOS app that guides users to perform tasks on Mac.](https://www.aidanandrews.info/projects/guideme/) | Swift, SwiftUI, macOS

### [WNA | Chrome extension that guides users with a mouse pointer.](https://www.aidanandrews.info/projects/web-navigation-assistant/) | TypeScript, Chrome Extension API

## Leadership, Community Engagement & Extracurriculars

### Pro Bono Projects

- Design and develop apps, AI tools, and websites for friends, family, and community members **at no cost**, solving real-world problems across diverse domains.

### Former Division 1 College Ice Hockey Player | University Of Illinois Men's ACHA Division 1 Hockey

### Developed App for Plastic Surgeon | Facilitates patient database management and surgical procedure simulations

### Chess | Rated 2000 over-the-board, Training to become a FIDE Master

### BuildIllinois Cohort Team | Building and fostering startups at UIUC

### [Treasurer & Co-Founder of Illini Business Forum](https://one.illinois.edu/illinibusinessforum/leadership-team/) | Investment Banking, Accounting, and Consulting at UIUC

### [Content Creation](https://www.youtube.com/@aidanandrews) | Streamed myself working 80+ hours a week on [youtube](https://www.youtube.com/@aidanandrews) and amassed 13k+ followers, 1M+ views

## Technical Skills

- **Languages**: C++, Python, TypeScript, Kotlin, JavaScript, Java, Rust, SQL, Swift
**Developer Tools**: Git, Linux, CLI, Docker, AWS, GCP, Vercel, CUDA, CI/CD
**Robotics**: ROS2, Isaac Sim/Lab, MuJoCo, Teleoperation, Sim-to-Real
**AI/ML**: PyTorch, TensorFlow, Transformers, HuggingFace, OpenAI API, RAG, Embeddings, Vector Search, Fine-Tuning, RLHF/RFT, CrewAI, LangChain, VLA, VLM, Prompt Engineering, Agentic Systems, Multi-Modal LLMs, LLM, diffusion models, reinforcement learning
**Web & Cloud**: React/Next.js, Flask, FastAPI, Supabase, Postgres, Firebase, Redis, OAuth, RBAC, REST, Streaming APIs
**Data**: Postgres, Vector DBs, Object Storage, Knowledge Graphs, Document Ingestion, Chunking, Data Pipelines

## Other

- **Clubs/Organizations**: James Scholar, NSBE, MEP
**Community**: Run educational Discord server (1k+ members) focused on CS, ML/AI, Math, Physics, education, and life
