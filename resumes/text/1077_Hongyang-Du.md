# Hongyang Du

Providence, RI | [Website](https://hongyang-du.github.io/) | [LinkedIn](https://www.linkedin.com/in/hongyangdu) | [Github](https://github.com/SmashedPython)

## Education

### Brown University — M.S. Computer Science (AI/ML Track) (Aug 2025 – May 2027)

GPA 4.0/4.0

### University of Maryland, College Park — B.S. Computer Science (Honors), Minor in Mathematics (Aug 2021 – May 2025)

GPA 3.8/4.0

## Professional Experience

### iFlytek-Machine Learning Engineer Intern | Agriculture MLLM Team (June 2024 – Aug 2024)

- Pretrained a 2B Chinese LLM from scratch based on the LLaMA2 architecture (e.g., RoPE positional encoding, RMSNorm, SwiGLU). Employed SentencePiece Unigram tokenizer to enhance Chinese linguistic modeling.
- Combined ResNet hierarchical classification and YOLOv10 disease-spot detection to classify over 1,000 crop diseases and pests. Constructed RAG-enhanced prompts using visual clues and a knowledge graph.
- Finetuned the model using LoRA and reinforcement learning for domain-specific adaptation. Build a Chinese-centric pretraining pipeline with support for FSDP, gradient checkpointing, and customized preprocessing for Chinese text.

## Vision & Geometric Representation

### 3D Consistent Video Diffusion Model — [ICML 2026](https://hongyang-du.github.io/VideoGPA-Website/), CVPR Workshop 2026 (Oral) (June 2025 – Feb 2026)

- Developed a novel self-supervised framework that leverages a Geometry Foundation Model to distill 3D structural priors, addressing the long-standing challenge of temporal inconsistency and spatial drift in Video Diffusion Models.
- Introduced a training-free pipeline to automatically construct dense preference signals; by applying Direct Preference Optimization (DPO), the model effectively aligns video generation with physical geometric laws
- Significantly outperformed SOTA baselines in 3D consistency and motion coherence, achieving superior physical plausibility on complex real-world benchmarks with minimal data requirements.

### Implicit Neural Representation for Video Compression — [WACV 2026](https://arxiv.org/abs/2506.24127) (May 2024 – May 2025)

- Conducted empirical study of video compression methods based on INRs. Developed a unified benchmarking platform to evaluate models across metrics PSNR, MS-SSIM, bitrate, training time, and decoding speed on HD datasets.
- Proposed a novel architecture RNeRV, which introduced a Weight Token Masking mechanism and HyperNetwork decoupling to achieve flexible bitrate control and efficient model deployment. Demonstrated +1.27% average improvement in visual quality under equal training budgets and enhanced real-time inference throughput.
- Built the XINC (eXplainable INR Compression) tool to visualize neuron-level activation and contribution maps across layers and time steps, improving interpretability and facilitating model optimization for video streaming.

### Computational Geometry Algorithms and Visualization Tools — [SoCG 2024](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2024.92) (Sep 2023 – May 2024)

- Explored Hilbert Metric Space data structures and machine learning algorithms, contributing to developing a potential new data storage paradigm in Hilbert metric coordinates.
- Engineered algorithms for generating complex geometric objects using Lua and C++. Enhanced the Ipe extensible drawing editor with efficient tools for Euclidean, Hilbert, and Funk geometric shapes.

## VLMs & Agents

### Agent Skill Dependency-Aware Structural Retrieval — [Preprint](https://arxiv.org/abs/2604.05333) (Apr 2026)

- Structured massive agent skill libraries as an offline dependency graph and retrieved small, relevant skill bundles at inference (seeding + PageRank under a token budget) instead of loading the full library.
- Reduced context tokens while improving downstream reward for LLM-based agents operating over large skill sets.

### Self-Evolving Vision Language Models From Zero Data — [Preprint](https://arxiv.org/abs/2603.09206) (March 2025 – June 2026)

- Proposed a novel training paradigm that eliminates the need for human-annotated data ("zero data") by designing an innovative three-role collaborative pipeline: Proposer, Coder, and Solver
- Empowered the model to autonomously construct visually complex scenes via code generation; implemented Group Relative Policy Optimization (GRPO) with role-specific reward mechanisms for sequential, closed-loop training.
- Drive a comprehensive performance leap across base models (e.g., Qwen3-VL, Mimo-VL) with significant gains in multimodal understanding, mathematical reasoning, and coding capabilities.

### Vision Language Models Understanding and Hallucination (Jan 2025 – Aug 2025)

[NeurIPS 2025](https://wuxiyang1996.github.io/videohallu_page/), [CVPR 2025 Workshop [Oral]](https://openaccess.thecvf.com/content/CVPR2025W/TMM-OpenWorld/html/Li_A_Survey_of_State_of_the_Art_Large_Vision_Language_CVPRW_2025_paper.html)

- Designed VideoHallu dataset for hallucination detection in synthetic video understanding; proposed 2 novel metrics (temporal consistency, semantic mismatch) to quantify alignment between captions and dynamic video scenes.
- Implemented robust hallucination detection framework integrating frame-level caption matching, embedding similarity (CLIP/BLIP), and cross-frame alignment; enhanced via GRPO post-training with curriculum learning on video QA datasets incorporating counterintuitive commonsense and physics reasoning.
- Conducted a systematic survey of cutting-edge vision-language models (e.g., GPT-4V, Gemini, Qwen-VL), detailing their model architectures, instruction alignment mechanisms, and evaluation protocols.

## Publications

- **Vision & Geometric Representation**

### VideoGPA: Distilling Geometry Priors for 3D-Consistent Video Generation — H. Du, J. Ye, X. Cong, et al. (ICML 2026, CVPR Workshop 2026 (Oral))

[Paper](https://arxiv.org/abs/2601.23286) | [Web](https://hongyang-du.github.io/VideoGPA-Website/) | [GitHub](https://github.com/Hongyang-Du/VideoGPA)

### How to Design and Train Your Implicit Neural Representation for Video Compression — M. Gwilliam, R. Zhang, N. Padmanabhan, H. Du, et al. (WACV 2026)

[Paper](https://arxiv.org/abs/2506.24127) | [Web](https://mgwillia.github.io/vinrb/) | [GitHub](https://github.com/mgwillia/vinrb)

### Ipelets for the Convex Polygonal Geometry — N. Parepally, A. Chatterjee, A. Gezalyan, H. Du, et al. (SoCG 2024)

[Paper](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2024.92) | [Software](https://archive.softwareheritage.org/browse/directory/9bd3fa80632acd54ba70aaa6d413da809ef3d73d/?origin_url=https://github.com/GeneralCoder365/umd_ipelets&revision=a192a2a0ed086dee45ac6823bcd7892efcbabfe7&snapshot=4669f223bd0bd8b718bbc43fb7fe8eb5e4014aa6)

### A Cookbook of 3D Vision: Data, Learning Paradigms, and Application — H. Du, Z. Li, D. Liu, et al. (CVPR 2026 Workshop)

[GitHub](https://github.com/Hongyang-Du/awesome-3d-datasets)

- **VLMs & Agents**

### Graph of Skills: Dependency-Aware Structural Retrieval for Massive Agent Skills — D. Liu, Z. Li, H. Du, et al.

Preprint | [Paper](https://arxiv.org/abs/2604.05333) | [GitHub](https://github.com/davidliuk/graph-of-skills)

### MM-Zero: Self-Evolving Multi-Model Vision Language Models From Zero Data — Z. Li, H. Du, C. Huang, et al.

Preprint | [Paper](https://arxiv.org/abs/2603.09206) | [GitHub](https://github.com/zli12321/MM-Zero)

### VideoHallu: Evaluating and Mitigating Multi-modal Hallucinations for Synthetic Videos — Z. Li, X. Wu, Y. Qin, H. Du, et al. (NeurIPS 2025)

[Paper](https://arxiv.org/abs/2505.01481) | [Web](https://wuxiyang1996.github.io/videohallu_page/) | [GitHub](https://github.com/zli12321/VideoHallu)

### A Survey of State of the Art Large Vision Language Models: Alignment, Benchmark, Evaluations and Challenges — Z. Li, X. Wu, H. Du, et al. (CVPR 2025 Workshop (Oral))

[Paper](https://openaccess.thecvf.com/content/CVPR2025W/TMM-OpenWorld/html/Li_A_Survey_of_State_of_the_Art_Large_Vision_Language_CVPRW_2025_paper.html) | [GitHub](https://github.com/zli12321/Awesome-VLM-Papers-And-Models)

## Technical Skills & Award

- **Languages**: Python, Shell, Java, C++, Bash, Go, Rust, SQL, JS/HTML/CSS, OCaml, Lua, Racket, React, Matlab

**Dev Stack**: Spring Boot, Flask, Django, FastAPI, Node.js, RESTful APIs, Redis, MongoDB, Docker, Flutter, Next.js

**AI/ML Stack**: PyTorch, TensorFlow, Transformers, scikit-learn, OpenCV, LangChain, LlamaIndex, Haystack, NumPy
**Focus Areas**: Self-supervised Learning, Representation Learning, Reinforcement Learning, Contrastive Learning, 2D/3D Vision, Vision-Language Models, Transformers, Diffusion Models
**Awards**: Robert Ma Scholarship, Break Through Tech Scholarship, Dean’s List (7 semesters), AIME Qualifier (Top 5%), AMC 12 Top 1% Honor Roll of Distinction, TN State Math Competition 1st Place
