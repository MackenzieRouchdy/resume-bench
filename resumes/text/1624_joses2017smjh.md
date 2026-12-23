# Jose Sanchez Gonzalez

AI/ML Engineer | Deep Learning, Computer Vision, LLM Systems | [linkedin.com/in/jose-j-sanchez-gonzalez](https://linkedin.com/in/jose-j-sanchez-gonzalez-84a800257/) | [jose-sanchez-portfolio.vercel.app](https://jose-sanchez-portfolio-com.vercel.app/)

## Summary

- AI/ML Engineer with an M.S. in Artificial Intelligence. My work centers on the systematic development and benchmarking of deep learning models, emphasizing reproducibility and quantitative evaluation. I work primarily in PyTorch, addressing challenges in computer vision, 3D perception, and large language model systems. Recent projects include metric depth estimation for orchard robotics, a transformer built from first principles, calibrated agentic forecasting served over MCP, and containerized retrieval-augmented generation services.

## Experience

### Oregon State University — Graduate Teaching Assistant (Sep 2025 – Jun 2026)

Corvallis, OR

- Supported Operating Systems I (C++) and Computational Methods (COMSOL), covering concurrency, memory management, file systems, numerical methods, and simulation workflows.
- Led 2-hour studio sessions for 25+ students, held office hours, and provided programming, debugging, and modeling support.

### Oregon State University — Math and Computer Science Tutor (Nov 2022 – Jun 2025)

Corvallis, OR

- Tutored 50+ students in math, programming, and CS fundamentals, adapting technical explanations to different backgrounds and skill levels.

## Skills

- **Languages:** Python, C++, C, SQL, Java, Kotlin
**ML & Deep Learning:** PyTorch, scikit-learn, XGBoost, NumPy, Pandas, CNNs, Transformers, Attention, LSTMs/GRUs, Autoencoders, Reinforcement Learning
**Computer Vision & 3D:** DINOv2, Vision Transformers, OpenCV, PointNet, RGB-D & Stereo Depth Estimation, Camera Calibration, Blender
**LLM & Agents:** Retrieval-Augmented Generation (RAG), LangGraph, Model Context Protocol (MCP), LlamaIndex, Ollama, pgvector, Vector Search, Constrained Decoding
**Infrastructure:** Docker, FastAPI, PostgreSQL, MySQL, MongoDB, Redis, Linux, Git, ROS2, NVIDIA Isaac Sim, Slurm/HPC

## Education

### Oregon State University — M.S. in Artificial Intelligence (Graduated Jun 2026)

Corvallis, OR

### Oregon State University — B.S. in Computer Science (Applied Route, Data Science), Mathematics Minor (Graduated Jun 2025)

Corvallis, OR

## Projects

### [Vision-Based Metric Depth Estimation for Robotic Pruning](https://jose-sanchez-portfolio-com.vercel.app/projects/depth-estimation-robotic-pruning) | Python, PyTorch, DINOv2, CNNs, Blender, OpenCV

- Built a synthetic-orchard pipeline in Blender rendering RGB, per-pixel ground-truth depth, masks, and full camera intrinsics/extrinsics, then benchmarked monocular, scale-calibrated, fine-tuned, and multi-view RGB-D models under one protocol: 10 trees, 5 seeds, fixed frame budget, one design change at a time.
- DINOv2 RGB+D multi-view refinement over 3 stereo pairs cut validation RMSE from 0.0550 m to 0.0445 ± 0.0057 m; a streaming least-squares scale/shift fit aligned predictions to metric depth in one constant-memory pass over 24k+ images.
- Profiled deployment latency alongside accuracy: 484.7 ms per 6-view group (80.8 ms amortized per depth map) vs. 333.6 ms per monocular frame, making the speed/precision trade-off explicit.

### [Agentic Soccer Prediction over MCP](https://jose-sanchez-portfolio-com.vercel.app/projects/agentic-soccer-mcp) | Python, LangGraph, MCP, XGBoost, Conformal Prediction, FastAPI, Docker

- Built an offline forecasting stack—leakage-guarded features into XGBoost with isotonic calibration and split-conformal prediction sets, reconciled against a Dixon-Coles score grid—and served it through a FastAPI gateway into a LangGraph orchestrator driving three MCP servers (odds, news, inference), with a human-in-the-loop interrupt before any staking suggestion.
- On 102 World Cup 2026 matches, trained strictly pre-tournament: 0.9013 log loss and 62.7% accuracy vs. 47.1% for the prior, with split-conformal coverage at 0.951 against a 0.90 target.

### [DoM: Decoder-Only Transformer for Math Word Problem Translation](https://jose-sanchez-portfolio-com.vercel.app/projects/dom-math-transformer) | Python, PyTorch, NLP, Transformers

- Collaboratively implemented a decoder-only sequence-to-sequence transformer in PyTorch with a custom tokenizer, vocabulary, and dataloader, translating ~30,000 MathQA word problems into executable computational graphs.
- Designed a constrained decoding method that guarantees valid directed acyclic graph construction, reaching 77.45% exact-match accuracy and 84.78% BLEU on the test set.

### [MetaNaviT: LLM-Powered File Organizer](https://jose-sanchez-portfolio-com.vercel.app/projects/metanavit) | Python, FastAPI, PostgreSQL, pgvector, LlamaIndex, Ollama, Docker

- Built a containerized retrieval-augmented generation service that indexes local, cloud, and web sources, using pgvector and locally hosted LLMs for semantic search, metadata extraction, hierarchical indexing, and automated file structuring.

## Leadership & Activities

- **Berkeley Humanoid Lite Build** (in progress): Independently constructing an open-source humanoid robot, focusing on mechanical assembly, soldering, and CAD design. Integration of ROS2 and NVIDIA Isaac Sim aims to enable motion control and reinforcement learning.
- **ICPC Programming Contest Club** and **Jujitsu Club**: Competitive programming practice; regular training.
