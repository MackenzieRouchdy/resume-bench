# Xinye Yang

Seattle, WA | [LinkedIn](https://www.linkedin.com/in/xinye-charlie-yang-939674286/) | [GScholar](https://scholar.google.com/citations?user=xEgmvx4AAAAJ&hl=en) | [GitHub](https://github.com/Yangxinyee) | [Website](https://yangxinyee.github.io)

Software engineer at AWS Kiro building **agentic AI** developer tools end-to-end — LLM context/memory systems, **multi-agent orchestration** and automation frameworks, **inference optimization and model serving**, and full-stack product engineering. Part-time researcher at CU Anschutz on **reliable clinical AI**: EHR data infrastructure, patient world models and medical imaging AI.

## Education

### Brown University — Master of Science in Computer Science (GPA: 4.0/4.0, straight A's) (Sep. 2024 – May 2026)

Providence, RI

- Courses: Software Engineering, Database Systems, Multi-Agent Systems, Self-Supervised Learning, etc.

### University of Science and Technology Beijing — Bachelor of Engineering in Artificial Intelligence (GPA: 3.83/4.0) (Sep. 2020 – Jun. 2024)

Beijing, China

- Courses: Algorithms and Data Structures, Operating Systems, Computer Networks, Linear Algebra, etc.

## Experience

### Software Development Engineer — Amazon Web Services (AWS) | Agentic AI ([Kiro](https://kiro.dev/)) Team (Jul. 2026 – Present)

Seattle, WA

- **Design an AI automation framework for agent-driven workflows**, standardizing multi-step **tool calling and orchestration (MCP)**, execution state management, and failure recovery to make long-running agent sessions reliable and observable.
- **Evolve LLM context and memory systems** (compaction, retrieval, context scheduling under token budgets), **reducing inference cost and latency** while preserving response quality for long-running developer workflows.
- **Built CI pipelines and integration-test infrastructure** for AI features, adding **automated LLM evaluation (evals)** and regression gates that raise launch confidence and release velocity.
- **Contributor to [KiroCrew](https://github.com/kirodotdev/KiroCrew)** (open-source **multi-agent** workspace built on **kiro-cli** and the **Agent Client Protocol (ACP)**): improved gateway-restart resilience for **persistent, checkpointed agent sessions** (message redelivery / duplicate-frame handling) and hardened **redaction and sandboxing** across WebSocket and Slack egress paths.

### Research Assistant (Part-time) — University of Colorado Anschutz School of Medicine (Jul. 2026 – Present)

Remote

- Built **[EHR2Trace](https://github.com/Yangxinyee/ehr2trace)**, open-source EHR infrastructure that converts hospital exports into **OMOP CDM and MEDS** with row-level lineage and **55 validation checks**; converted **846.4M events** across three clinical datasets and detected all 28 injected faults; released on **PyPI** (v0.8.0).
- Research **patient world models and clinical AI agents**: evaluated whether **Claude and Codex agents can repair a patient world model** by editing its weights, and audited reasoning gains from **weight-space programming**; all code, transcripts and outputs released.
- Research **reliable medical imaging AI**: reliability stress testing and **decision-time routing** for chest X-ray vision–language models, and **confidence-gated cloud–edge cascade** triage (CHASE 2026; *Smart Health* 2026).

### Software Development Engineer Intern — Amazon Web Services (AWS) | Agentic AI ([Kiro](https://kiro.dev/)) Team (Jun. 2025 – Aug. 2025)

Seattle, WA

- **Designed and implemented the core distributed context compaction system** for Kiro IDE using TypeScript and Node.js, combining hierarchical recursive compression with RAG powered by Amazon S3 Vectors and OpenSearch Serverless, achieving 80–90% compression while ensuring scalability and reliability.
- **Drove the production launch serving 100K+ users**, improving distributed system performance and context relevance through rigorous benchmarking, strategy evaluation, and close collaboration with applied scientists.
- **Built a full-stack distributed solution** integrating the VS Code Extension API with backend RESTful services and a vector retrieval pipeline using Bedrock Embeddings and LangChain; resolved critical UI/UX issues, **enhancing developer productivity and overall experience.**

### Software and Machine Learning Engineer — Beijing, China (Sep. 2023 – May 2024)

Chinese Academy of Sciences, Institute of Automation

- Developed a **real-time patient monitoring system** with **high availability** and **scalable architecture**, securing a software patent and national grant, and significantly improving ICU response speed.
- Designed and deployed a hybrid solution combining **PyTorch-based Key Point Detection**, **Optical Flow Analysis**, and a **React web app** for **real-time data processing and visualization**, integrating **MySQL** and **MQTT** to achieve high performance and scalability.

## Publications & Patents (11 publications, 54 citations — Google Scholar)

- **SAFE-T: A Survey and Framework for Trustworthy Healthcare AI Agents in the Internet of Medical Things.** Xinye Yang, Yitong Shen, Yizhu Wen, Jingzhe Zhang, Yumeng Zhang, Yiting Wang, et al. *IEEE Internet of Things Journal*, 2026.
- **Can AI Agents Repair Patient World Models?** Xinye Yang, Yuli Wang, Harrison Bai. *arXiv:2612.13763*, 2026.
- **Steering Out of the Loop: Does Weight-Space Programming Add Reasoning Ability?** Xinye Yang, Yuli Wang, Harrison Bai. *arXiv:2611.38097*, 2026.
- **Exploratory Evaluation of Radiology Report Embeddings and Mammographic Radiomics for Post-Cryoablation Biopsy and Biopsy-Proven Ipsilateral Breast Tumor Recurrence.** Samarth Dubey, Nathan Collins, Xinye Yang, Irvin Akinseye, Zhicheng Jiao, Scott Collins, et al. *Clinical Breast Cancer*, 2026.
- **EHR2Trace: Auditable EHR Data Infrastructure for Patient World Models and Clinical Agents.** Xinye Yang, Yuli Wang, Cheng Ting Lin, Harrison Bai. *arXiv:2609.38193*, 2026.
- **Reliability Stress Tests and Decision-Time Routing for Chest X-ray Vision–Language Models.** Xinye Yang, Zhusi Zhong, Scott Collins, Grayson Baird, Xuyu Wang, Zhicheng Jiao. *IEEE/ACM Conference on Connected Health: Applications, Systems and Engineering Technologies (CHASE 2026) Workshop*. **Oral.**
- **Confidence-Gated Cloud-Edge Cascade Triage via Variational Risk Minimization for Medical Imaging.** Xinye Yang, Zhusi Zhong, Scott Collins, Michael Bernstein, Grayson Baird, Terrence Healey, Michael Atalay, et al. *Smart Health*, 41, 100689, 2026. **Oral at CHASE 2026.**
- **U.S. Provisional Patent: An Integrated Platform for Intelligent Radiology Reporting and Evaluation.** Inventors: Xinye Yang, Zhusi Zhong, Scott Collins, Michael Bernstein, Grayson Baird, Zhicheng Jiao. *Filing Date: January 28, 2026.*
- **A Unified Platform for Radiology Report Generation and Clinician-Centered AI Evaluation.** Zhuoqi Ma, Xinye Yang, Zach Atalay, Andrew Yang, Scott Collins, Harrison Bai, Michael Bernstein, et al. *medRxiv*, 2025. [[Link]](https://www.medrxiv.org/content/10.1101/2025.07.07.25331018v1)
- **The AI Challenge: A Turing Test Pilot Study of Attendings and Residents in Identifying AI-Generated Content.** Zhuoqi Ma, Xinye Yang, Zachary Atalay, Zhusi Zhong, Scott Collins, Harrison Bai, et al. *Meta-Radiology*, 100199, 2025.
- **Understanding the Brain with Attention: A Survey of Transformers in Brain Sciences.** Cheng Chen, Huilin Wang, Yunqing Chen, Zihan Yin, Xinye Yang, et al. *Brain-X*, 1(3), e29, 2023.
- **Optimization of CNN for Diagnosis on Lung Disease by Lung Segmentation and Rib Suppression.** Xinye Yang, Yuhang Liu, Zhiwei Lin, Lingyu Zhong, Teoh Teik Toe. *2022 15th International Symposium on Computational Intelligence and Design (ISCID)*, pp. 254–259, IEEE, 2022.

## Service

- **Journal Reviewer** (33 manuscripts, 9 journals): IEEE Internet of Things Journal, IEEE Transactions on Biomedical Engineering, ACM Transactions on Computing for Healthcare, Quantitative Imaging in Medicine and Surgery, Computerized Medical Imaging and Graphics, BMC Medical Imaging, etc.
**Volunteer**: IEEE/ACM CHASE 2026

## Technical Skills

- **Languages**: TypeScript, JavaScript, Python, Java, C/C++, Go, SQL, HTML/CSS
**AI & LLM Systems**: LLM inference optimization (SGLang), model serving & routing, RAG, vector search, multi-agent systems, agent orchestration (LangChain, LangGraph, CrewAI, MCP, ACP), tool calling / function calling, context engineering, prompt engineering, LLM evals, fine-tuning, PyTorch, TensorFlow
**Clinical Data & Imaging**: OMOP CDM, MEDS, MIMIC-IV, DICOM/NIfTI, medical vision–language models, radiomics
**Cloud & Infrastructure**: AWS (Bedrock, S3 Vectors, OpenSearch Serverless), Docker, CI/CD (GitHub Actions), microservices, distributed systems, observability, performance profiling, Linux, Git
**Frameworks**: React, Vue, Node.js, Flask, FastAPI, SpringBoot, MySQL, PostgreSQL, Redis
