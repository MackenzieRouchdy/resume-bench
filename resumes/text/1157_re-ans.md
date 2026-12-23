# An Ngo

[linkedin.com/in/anngo1006](https://www.linkedin.com/in/anngo1006/) | [github.com/re-ans](https://github.com/re-ans)

## Education

### University of Texas at Austin — Bachelor of Science in Computer Science, Minor in Business & Data Science (May 2028)

GPA: 3.5

## Experience

### Dell Technologies — Software Engineer Intern (May 2026 – August 2026)

Austin, Texas

- Architected a **multi-agent Root Cause Analysis system** using **LangGraph** and **LangChain**, orchestrating **6 specialized agents** across a **9-node parallel DAG workflow** to autonomously triage production incidents end-to-end, reducing **manual investigation** effort by **70% (20 hours/week)** across the engineering team.
- Engineered **6 domain-specific RAG pipelines** with **ChromaDB** and **semantic embeddings** integrating an **LLM-powered reranker**, indexing Jira issues, Confluence docs, source code, and KB articles to accelerate context-aware retrieval by **40%**.
- Built **autonomous tool-calling loops** via **OpenAI function-calling**, enabling agents to SSH into production VMs using **Paramiko** to diagnose/reproduce issues across **17 log categories**, and stream terminal output via **Socket.IO** and **xterm.js**.
- Developed a **concurrent investigation engine** supporting **multiple parallel RCA workflows**, process-wide **ChromaDB write locks**, and **async background workers** built on **React**, **Flask**, and **PostgreSQL** with **OIDC/JWT** multi-user auth.

### NextCreator — Software Engineer Intern (May 2025 – August 2025)

Austin, Texas

- Engineered and developed a full-stack application using **Next.js, Tailwind CSS, and TypeScript** on the frontend and an **Express** backend, leading to a **30%** improvement in page load times.
- Integrated and configured essential third-party services including **Stripe** for secure **payments** and **Clerk** for robust user **authentication**, resulting in a **streamlined user experience**.
- Collaborated effectively within an **Agile** team of 5 software engineers, designing UI/UX flows that led to a **20%** increase in **user retention** over a three-month period.

### University of Texas at Austin - Robotics Lab — Research Student - Autonomous Intelligence Robots (January 2025 – December 2025)

Austin, Texas

- Designed a **transformer-based predictive model** to estimate handover timing and 3D spatial location for human–robot object transfers, improving interaction smoothness and safety.
- Built a multi-modal handover dataset using **Azure Kinect** depth sensing, **MediaPipe** Hands, **MANO**, and **SMPL** to capture fine-grained hand pose and full-body motion during human-to-human handovers.
- Developed a camera-calibrated data pipeline with **AprilTags/AR** tags to generate ground-truth labels and support **model training and evaluation**.

## Organizations & Extracurricular

### PantryAI - Texas Luminescence — Full Stack Team Lead (August 2025 – December 2025)

Austin, Texas

- Led **full-stack development** of PantryAI using **Expo/React Native, Supabase, EC2, and Docker**, coordinating across frontend, backend, and cloud services to deliver a recipe discovery and inventory management platform.
- Integrated **ML/AI capabilities** utilizing **vector embeddings, a RAG pipeline, and ChromaDB**, collaborating with ML teammates to ship **LLM-powered recipe generation** and inventory detection features.

### Longhorn Developers — Software Engineer (January 2025 – May 2025)

Austin, Texas

- Developed features for **UT Registration Plus** using **React and TypeScript**, shipping a **real-time visual indicator** for course availability across **5,000+ classes** for the extension's **60,000+ users**.
- Automated the release workflow using **GitHub Actions CI/CD**, configuring build, test, and deploy pipelines on code merge to reduce deployment time and streamline the team's release cadence.

## Projects

### PintOS | C, x86 Assembly, GCC, GDB

- Architected a **Unix-like process and file system layer** using **ELF loading** with **x86 cdecl argument passing** and **multi-level indexed inodes**, supporting **18 system calls**, per-process file descriptor tables, dynamic file growth up to **8MB**, and **hierarchical subdirectories**.
- Implemented **demand-paged virtual memory** using a **hash-based supplemental page table** and **bitmap-managed swap space**, enabling on-demand stack growth with **clock (second-chance) frame eviction** and **frame pinning** during I/O.
- Built a **preemptive priority thread scheduler** with **nested priority donation** using sorted ready lists, chain priority inheritance, and a **semaphore-based alarm clock**, passing rigorous concurrency tests while eliminating busy-wait overhead.

## Technical Skills

- **Languages:** Python, JavaScript/TypeScript, Java, C++, C#, SQL/MySQL, HTML/CSS
**Frameworks & Libraries:** LangGraph, LangChain, React, Next.js, Flask, Node.js, PyTorch, NumPy, Spring Boot, Socket.IO
**Tools & Platforms:** Git, GitHub, Docker, GCP, AWS, Nginx, ChromaDB, PostgreSQL, MongoDB, Jira, Confluence, Figma
