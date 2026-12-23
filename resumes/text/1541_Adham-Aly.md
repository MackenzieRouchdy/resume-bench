# Adham Aly

Oakville, ON | [linkedin.com/in/adhamalysaleh](https://www.linkedin.com/in/adhamalysaleh/) | [github.com/adham-aly](https://github.com/adham-aly) | [adhamaly.com](https://adhamaly.com)

## Education

### University of Toronto — Honours Bachelor of Computer Science (BCS), Computer Science Specialist (AI Focus) (Sept. 2026 – 2030 (Expected))

Toronto, ON

### White Oaks Secondary School — International Baccalaureate (IB) Diploma (Sept. 2022 – July 2026)

## Technical Skills

- **Languages**: C++, C, Python, Rust, Java, TypeScript, SQL, Metal Shading Language
**Machine Learning**: Training transformers in PyTorch, model bring-up and optimization
**ML Systems & Robotics**: Parallel GPU kernels for LLM inference, profiling forward passes, compiling models for accelerators with MLIR and LLVM, computer vision
**Software Engineering**: Data structures and algorithms, React, GitHub, CI/CD, Docker, AWS, Vercel, Supabase, Render, monitoring, Claude Code, agentic workflows and software factories

## Projects

### LLM Inference Engine — Runs Local Models on the GPU | C++, Metal, Metal Shading Language, GGUF

- Built an inference engine from scratch in C++ that brings up language models on a Mac's GPU: it reads a GGUF file, loads the weights, and runs the forward pass through Apple's Metal API, with no ML framework underneath
- Wrote GPU compute kernels in Metal Shading Language for the operations in the forward pass, including matrix multiplication, activations, and softmax, and used the engine to run local models
- Now optimizing performance, profiling the forward pass to find and remove bottlenecks

### GPT-Style Language Model — Text-Generating Transformer | C++ (No Libraries)

- Wrote a decoder-only transformer from scratch, coding every part by hand: matrix operations, embeddings, masked self-attention, feed-forward layers, backpropagation, the optimizer, and the training loop
- Trained it on text to predict the next token, and generated new text by sampling one token at a time

### Human-Like Chess Transformer — Trained on Real Games by Rating Band | Python, PyTorch, Lichess Data

- Built and trained a 4.6M-parameter transformer in PyTorch on 10,000 public Lichess games, so it learns how people at a given rating play, mistakes included, instead of weakening a strong engine
- Broke an open-ended goal, human-like play, into a Python pipeline: selecting games by player rating, encoding them as tokens, training the model to predict the next move, and playing its predictions on the board

### [Quartermaster](https://github.com/flotilla-labs/quartermaster) — Open-Source Multi-Agent Coding Orchestrator | Rust, Tokio, SQLite, MCP, GitHub API

- Architected an agentic workflow that splits coding work across parallel agents, each in its own git worktree, picks each agent's model from 489 across 9 providers, and lands the work as pull requests
- Gated AI-generated code: an independent reviewer agent must approve the exact commit, CI failures must be root-caused before a fix ships, and merges are pinned to the approved commit
- Designed a fault-tolerant state layer: in-memory SQLite mirrored to disk, at-least-once event delivery, and restart recovery that can never double-merge a pull request

### [WMOJ](https://wmoj.ca) — Open-Source Competitive Programming Judge | TypeScript, Next.js, PostgreSQL, Docker, C

- Co-founded a full-stack judge with 80 problems, timed contests, and live leaderboards, used by 3+ Halton District School Board schools, and built its grading server, which sandboxes untrusted Python and C++ submissions
- Found and fixed a bug that graded 94 real timeouts as wrong answers, using a C program to log exact CPU time
- Wrote 190+ unit tests and 39 end-to-end scenarios that CI replays against the real Docker image on every push, and ran a security review that fixed 70 defects and added 64 PostgreSQL row-level security policies

### [Dr. Rocket](https://github.com/MoizDev/Dr.-Rocket) — Open-Source Racket IDE with a Debugger and Code Visualizer | Rust, wgpu, Racket

- Built a GPU-rendered IDE with 0.2 ms keystrokes and 0% idle CPU, adopted by University of Waterloo first-years, with DrRacket's stepper and debugger plus a visualizer that animates call frames, lists, and trees as code runs

## Experience

### President, Competitive Programming & Director, WOSS TriOlympiad — Oakville, ON (Sept. 2024 – July 2026)

Computer Science Club, White Oaks Secondary School

- Responsible for teaching 50+ students data structures, algorithms (DFS, BFS, Dijkstra's, dynamic programming), and competitive programming each week to prepare them for the Canadian Computing Competition (CCC)
- Led a 15+ person executive team and ran a three-day physics, math, and CS competition drawing 100+ students
