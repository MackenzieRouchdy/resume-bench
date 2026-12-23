# Keyu He

Master in NLP@CMU SCS | NLP Researcher | Pittsburgh, Pennsylvania, US | https://keyu-he.github.io/

## Summary

Master of Intelligent Information Systems (MIIS) student at Carnegie Mellon University. Previously earned B.S. from USC with double major in Computer Science and Applied & Computational Mathematics. Passionate about socially intelligent AI systems and human-centered AI evaluation.

## Education

### Carnegie Mellon University — Master's — Master of Intelligent Information Systems (MIIS) (2025-08-01 – 2027-05-01)

Pittsburgh, PA | https://www.cmu.edu/

**Score:** 4.14/4.33

- Advanced Natural Language Processing (A+)
- Multimodal Machine Learning (A+)
- Prompt Engineering (A+)
- Introduction to Question Answering (A)
- Independent Study in Language Technologies (A)
- Directed Study in Language Technologies (A)

### University of Southern California — Bachelor's — Computer Science and Applied & Computational Mathematics (2021-08-01 – 2025-05-01)

Los Angeles, CA | https://www.usc.edu/

**Score:** 3.98/4.00

Minor in Artificial Intelligence Applications. Specializations in Applied Analytics and Video Game Programming (USC Viterbi ITP). Dean's List, USC Dornsife and USC Viterbi (2021-2025).

- Language Models in Natural Language Processing (A)
- Applied Machine Learning for Natural Language Processing (A)
- Applied Neural Networks (A)
- Capstone: Design and Construction of Large Software Systems (A)
- Mathematical Statistics (A)
- Probability Theory (A)
- Numerical Methods (A)

## Publications

### Exploring Multi-Player Social Games as Verifiable Training Grounds for Large Language Models — 3rd Social Simulation with LLMs Workshop @ AAAI 2027 (2027-02)

https://arxiv.org/pdf/2611.31821

**Author:** Keyu He, Michael Li, Jiarui Liu, Mingqian Zheng, Koichi Onoue, Tongshuang Wu, Maarten Sap

Training Qwen3 models with RLVR on the rule-decided outcomes of three hidden-role social games beats prompting and SFT, and the gains carry over to held-out games, unseen opponents, and a 17-game leaderboard.

### SocialGym: Evaluating LLM Social Intelligence through Verifiable Multi-Agent Games — Preprint (2026-08)

https://arxiv.org/pdf/2608.09128

**Author:** Keyu He, Xuhui Zhou, Maarten Sap

SocialGym is a benchmark of 22 multi-agent social games with outcomes decided by game rules; an Elo tournament rates ten LLMs in every game and role without an LLM judge.

### RECAP: An End-to-End Platform for Capturing, Replaying, and Analyzing AI-Assisted Programming Interactions — ACL 2026 Demo (2026-07)

https://arxiv.org/pdf/2605.01104

**Author:** Keyu He*, Qianou Ma*, Valerie Chen, Wayne Chi, Tongshuang Wu

RECAP captures AI chat and code edits in VS Code, merges them into replayable timelines, and provides analysis modules for studying developer-AI interaction patterns.

### Believing without Seeing: Quality Scores for Contextualizing Vision-Language Model Explanations — ACL 2026 (2026-07)

https://arxiv.org/pdf/2509.25844

**Author:** Keyu He, Tejas Srinivasan, Brihi Joshi, Xiang Ren, Jesse Thomason, Swabha Swayamdipta

We introduce Visual Fidelity and Contrastiveness -- two explanation quality scores that help users more appropriately rely on vision-language model predictions without seeing the image.

### ELI-Why: Evaluating the Pedagogical Utility of LLM Explanations — Findings of ACL 2025 (2025-07)

https://arxiv.org/pdf/2506.14200

**Author:** Brihi Joshi*, <b>Keyu He*</b>, Sahana Ramnath, Sadra Sabouri, Kaitlyn Zhou, Souti Chattopadhyay, Swabha Swayamdipta, Xiang Ren

Evaluate the pedagogical utility of LLMs in tailoring explanations to users with different educational backgrounds.

### Attributing Culture-Conditioned Generations to Pretraining Corpora — ICLR 2025 (2025-04)

https://arxiv.org/pdf/2412.20760

**Author:** Huihan Li*, Arnav Goel*, Keyu He, Xiang Ren

This paper introduces MEMOed, a framework to analyze whether AI generations are driven by memorization or generalization, with a focus on cultural symbols.

## Research experience

### SocialGym — Carnegie Mellon University; with Prof. Maarten Sap (2026 – Present)

- Built SocialGym, a Python, game-agnostic N-agent environment with finite-state game logic, partial observability, and rule-defined rewards across 22 games, enabling reproducible multi-turn evaluation without LLM judges.
- Ran role-balanced tournaments for ten closed- and open-weight LLMs across 18 competitive and four cooperative games, covering 1,228 episodes per model; fit Bradley–Terry/Elo ratings and role-conditioned capability profiles.
- Designed SPaRTan, a training-free play–reflect–transfer loop, and compared it with Self-Refine, Reflexion, and generic game advice across within-game iteration and cross-game transfer.

### Social Games as Verifiable Training Grounds — Carnegie Mellon University; follow-up to SocialGym with Prof. Maarten Sap (2026 – Present)

- Trained Qwen3 models (1.7B, 4B, 32B) with SFT and multi-turn GRPO on three hidden-role games, using only rule-decided win/loss outcomes as the reward (no LLM judge); built single-seat, whole-team, and self-play training setups with LoRA and vLLM rollouts.
- Raised Qwen3-4B's win rate against the stronger Gemma-3-27B from 33% to 81% on training games and from 39% to 54% on held-out games, beyond the strongest prompting baseline; trained models gained 39–80 Elo on a 17-game leaderboard, with the 32B model second only to GPT-5-mini.
- Analyzed how play changes during training with rule-based log metrics, verified LLM speech labels, SOTOPIA-EVAL, and AI-LieDar, finding learned vote coordination, a shift toward unfalsifiable deception, and copying-driven overfitting.

### Believing without Seeing — USC DILL Lab; with Profs. Swabha Swayamdipta and Xiang Ren (2024 – 2026)

- Designed Visual Fidelity and Contrastiveness, two quality scores for VLM explanations, and evaluated their calibration against model correctness on A-OKVQA, VizWiz, and MMMU-Pro.
- Designed and ran Prolific studies with 300 annotations per dataset and condition; the combined scores improved users' correctness judgments by 11.1 percentage points and reduced false belief in incorrect predictions by 15.4 points.

### RECAP — Carnegie Mellon University; with Prof. Tongshuang Wu (2025 – 2026)

- Built an open-source VS Code instrumentation and replay platform in TypeScript that captures Copilot chats and fine-grained shadow-git edits, links AI suggestions to code, and supports extensible behavior analysis.
- Deployed RECAP with a cloud data pipeline in a Spring 2026 CMU software engineering for machine learning course, capturing 2,034 prompts and 8,239 code edits from 41 students across 406 work sessions.

### ELI-Why — USC INK and DILL Labs; with Profs. Xiang Ren and Swabha Swayamdipta (2024 – 2025)

- Co-created a 13.4K-question benchmark for testing whether LLM explanations adapt to elementary, high-school, and graduate-level learners; led task, rubric, and prompt design and built the human-study web application.
- Ran two human studies across 811 participants and multi-metric analyses, showing GPT-4 explanations matched their requested grade level 50% of the time versus 79% for human explanations.

### Attributing Culture-Conditioned Generations to Pretraining Corpora — USC INK Lab; with Prof. Xiang Ren (2024 – 2024)

- Contributed large-scale corpus analysis, Python data engineering, and visualization to MEMOed, a framework for attributing culture-conditioned generations across 110 cultures.
- Built Google APIs survey infrastructure and a routing service that directed participants to culture-specific forms for scalable data collection.

## Work

### Machine Learning Engineer Intern — Adobe (2026-05-01 – 2026-08-01)

San Jose, CA

- Shipped 5+ agent skills via an agent skill generator merged into the team's shared skill repo, turning rough developer requests into standards-compliant skills grounded in internal prior art and self-audited against the agentskills.io spec.
- Developed the systematic quality measure for the team's agent recommendation pipeline, a reference-free 6-dimension rubric combining LLM-as-judge with deterministic checks, reproducible to 0.01–0.05 per-dimension variance across repeated runs and surfacing two systematic weaknesses for the team to act on.
- Took that measure to production across the org: ported it onto the internal GenAI evaluation service as a reusable scorer and staged it end-to-end for two enterprise customers, on a four-stage Databricks pipeline built to run it.

### Data Engineer Intern — CMind (2025-05-01 – 2025-08-01)

Remote

- Built a LangChain-based RAG prototype over an internal analytics DB (chunking, embeddings, FAISS indexing/retrieval, LLM answer synthesis) with metadata filters and notebook/API utilities.
- Designed CEO-speech trait metrics and an auto-evaluation pipeline with custom rubrics, achieving Fleiss' κ of 0.89–0.91 against human annotations.

## Teaching

### Graduate Teaching Assistant, 11-711 Advanced Natural Language Processing — Carnegie Mellon University, Language Technologies Institute (2026-08-01 – Present)

Pittsburgh, PA

- Supporting a graduate NLP research course covering modeling and learning algorithms and culminating in an original research project.

### Teaching & Grading Assistant — University of Southern California (2022-08-01 – 2025-05-01)

Los Angeles, CA

- Coordinated logistics and grading for two computer science courses (CSCI-102 and CSCI-360), serving approximately 300 students per term.
- Led weekly office hours and discussions for approximately 20 students, clarifying concepts and providing feedback on assignments.

## Service

### Reviewer — 3rd Social Simulation with LLMs Workshop: From Proxies to Populations @ AAAI 2027 (2026-11-01 – 2026-12-01)

https://sites.google.com/view/social-sims-with-llms/

## Projects

### VLM Hallucination Mitigation (2026-02 – 2026-04)

Training-free latent reflection for vision-language models, at Carnegie Mellon University.

- Built a training-free latent reflection module that monitors decoding entropy and injects reflection steps when the model is uncertain.
- Benchmarked against DAMO, VCD, OPERA, and DeGF on POPE/RePOPE/MMBench across LLaVA-1.5-7B, InstructBLIP-7B, and Qwen2-VL-7B.
- On RePOPE, raised LLaVA-1.5-7B accuracy from 84.0% to 90.3% with the lowest calibration error (ECE 0.028) among all methods compared.

### LLM Prompt Recovery (2024-03-01 – 2024-04-01)

https://www.kaggle.com/models/keyuhe02/mixtral-8x7b-instruct-finetuned

Developed a system to recover user prompts using fine-tuned Mixtral models, achieving top 3.4% in a Kaggle competition.

- Achieved a score of 0.65 using sentence-T5-base and sharpened cosine similarity.
- Ranked 75/2175 globally in the Kaggle competition.
- Published fine-tuned model on Kaggle for broader access.

### AI-Based Career Advisor (2024-11-01 – 2024-12-01)

Built an AI tool to assist users in planning career paths based on skills and interests.

- Developed a Streamlit-based interactive UI integrating GPT-4o for job suggestions.
- Implemented cosine similarity search for skill-job matching.
- Integrated Bing AI for real-time job application link retrieval.

### Enhancing Debugging Skills of LLMs with Prompt Engineering (2023-08-01 – 2023-11-01)

Improved LLM debugging capabilities through advanced prompt engineering techniques.

- Experimented with various prompting strategies to enhance debugging efficiency.
- Achieved significant improvements in LLM performance on debugging tasks.

### Automated Hate Speech Detection in Social Media (2023-09-01 – 2023-12-01)

Developed an advanced ML model for detecting hate speech, achieving 94% accuracy.

- Fine-tuned BERT for classification tasks.
- Enhanced online safety and inclusivity through robust model optimization.

## Skills

- **Programming:** C++, Python, Java, MySQL, HTML, CSS, JS, TS, x86-64 Assembly
- **Software:** PyTorch, Pandas, NumPy, Git, AWS, LaTeX, Mathematica, Matlab
- **Areas of Expertise:** Machine Learning, Natural Language Processing (NLP), Large Language Models (LLMs), Vision Language Models (VLMs), Data Science / Data Engineering
- **Languages:** Mandarin (native), English (professional)

## Awards

### USC CURVE Research Fellowship — USC Viterbi School of Engineering (2025-05)

Awarded in four terms (S24, Su24, F24, S25); total funding $6,750.

### Silver Medal, Kaggle Competition (2024-04)

https://www.kaggle.com/models/keyuhe02/mixtral-8x7b-instruct-finetuned

Ranked 75/2175 (Top 3.4%) on the global leaderboard, LLM Prompt Recovery Project.

### USC Academic Achievement Award (2022-12)

Awarded in Fall 2022, Spring 2023, Spring 2024, and Fall 2024. Covered 11 units of tuition costs in total, amounting to approximately $24,000.

### 4th Place, USC Integral Bee Competition (2022-04)

Ranked 4th in the USC Integral Bee Competition.

### 1st Prize, International Linguistics Olympiad (2021-07)

Senior Level, Individual Open Round, China.

### 1st Prize, International Linguistics Olympiad (2021-07)

Senior Level, Team Open Round, China.
