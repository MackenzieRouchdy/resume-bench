# Nam Nguyen

Seattle, WA | [github.com/namdabest253](https://github.com/namdabest253) | [linkedin.com/in/nam-nguyen-ab93b6333/](https://www.linkedin.com/in/nam-nguyen-ab93b6333/)

## Education

**The University of Chicago** | Chicago, IL
B.S. Computer Science, B.S. Data Science | *Expected: May 2027*
GPA: 3.82/4.00
Relevant Coursework: Software Development, Systems Programming, Discrete Mathematics, Linear Algebra, Mathematical Foundations of Machine Learning, Theory of Algorithms, Distributed Systems, Computer Security

## Experience

**Driving Forward** | Chicago, IL
*Software Engineer Intern* | June 2025 – August 2025

- Engineered a Retrieval-Augmented Generation (RAG) chatbot using Google Gemini, ChromaDB vector database, and semantic embeddings, ingesting and indexing data from 40+ university partner websites to enable context-aware query answering and reduce LLM hallucinations by 60%.
- Rebuilt nonprofit web infrastructure on WordPress with a custom PHP theme and optimized frontend performance through critical CSS extraction, asset lazy loading, and a minified build pipeline, improving Core Web Vitals and increasing weekly traffic by 15% and pages-per-session by 20%.
- Developed and deployed a full-stack LLM application with a React frontend and FastAPI backend exposing REST APIs for conversational retrieval and vector search, deployed on Render with average response latency of <80ms.

## Projects

**Minecraft 3D Structure Generation** – Generative deep learning for 3D voxel worlds
[github.com/namdabest253/minecraft-voxelgen](https://github.com/namdabest253/minecraft-voxelgen) | Python, PyTorch, HDF5, Google Colab

- Built an end-to-end deep learning pipeline for 3D voxel generation using a custom Variational Autoencoder (VAE) with residual vector quantization and a latent diffusion prior, compressing 32×32×32 voxel structures (3,717 block types) into a discrete 8×8×8 latent representation with 96%+ codebook utilization.

- Designed and optimized neural network architecture with a dual-head decoder separating volume prediction and block-type classification, improving reconstruction accuracy from 21.6% to 66.9% after 10 architecture iterations.

- Debugged model training instability by implementing a Straight-Through Estimator and fixing a LayerNorm inverse transform bug in the generation pipeline, recovering 47.5pp of model accuracy without model retraining.

**Multi-Agent Research Debate System** – AI agent framework for structured research decision-making
[github.com/namdabest253/research-arbiter](https://github.com/namdabest253/research-arbiter) | Python, LLM Agents, Claude Code, arXiv API, Semantic Scholar API

- Architected a multi-agent LLM debate system using 11 Claude Code native agents across three epistemological roles with a supervisor orchestrating 2-round debates, post-debate falsification, and overconfidence calibration.

- Developed a Python CLI integrating arXiv and Semantic Scholar APIs with PDF parsing, citation graph traversal, and knowledge base indexing; implemented caching to reduce repeat query latency to <100ms.

- Created a research retrieval pipeline that aggregates findings from 15+ academic surveys and injects evidence into agent prompts to mitigate LLM training data cutoff limitations.

**Rainier Route** – A public transit and biking integration app for the Seattle Metropolitan
[github.com/namdabest253/rainierroute](https://github.com/namdabest253/rainierroute) | React, JavaScript, Node.js, Google Maps API, GTFS

- Designed a multi-modal routing engine generating and scoring 5 parallel route combinations (bike-only, transit-only, and 3 bike-to-transit variants) using Haversine distance optimization for nearest-station selection and weighted duration scoring, reducing estimated commute times by up to 20%.
- Built a Node.js REST API orchestrating parallel requests across Google Maps Platform (Directions, Places) and GTFS-Realtime feeds from King County Metro and Sound Transit, with Docker-containerized deployment and graceful transit fallback, achieving under 500ms per route calculation.
- Built a React frontend with dynamic polyline rendering on Google Maps, visualizing multi-segment routes with distinct bike/transit color coding and turn-by-turn navigation, achieving a 4.3/5 usability rating in user testing.

**Syncy** – Cross-platform social music & universal playlist sharing app
[https://github.com/syncyio534/syncy-backend, https://github.com/syncyio534/syncy-frontend](https://github.com/syncyio534/syncy-backend,%20https://github.com/syncyio534/syncy-frontend) | React, TypeScript, FastAPI, PostgreSQL, OAuth 2.0, Supabase

- Built a full-stack playlist conversion platform with a FastAPI async backend and React/TypeScript frontend, integrating 4 music streaming services (Spotify, Apple Music, YouTube Music, SpotAPI) via OAuth 2.0 PKCE, MusicKit JS, and device code flows with encrypted token storage and auto-refresh.

- Engineered a track normalization pipeline using ISRC codes for cross-platform matching with a fuzzy search fallback (artist + title + duration tolerance), enabling playlist export across platforms with a TrackMapping cache layer to minimize redundant API calls.

- Designed a platform-agnostic playlist import system with batch processing, duplicate prevention, and JSONB track metadata storage across 5 database models, supporting multi-select import of user libraries with paginated API fetching from all connected services.

**Emergency Copilot** – AI-powered CCTV threat detection and dispatcher alert platform
[github.com/Ashy46/emergency-copilot, https://github.com/JohnstonLiu/emergency-copilot-api](https://github.com/Ashy46/emergency-copilot,%20https://github.com/JohnstonLiu/emergency-copilot-api) | Next.js, TypeScript, Bun, PostgreSQL, Gemini AI, LiveKit, Overshoot SDK

- Built a real-time CCTV surveillance platform with a two-stage detection pipeline: Overshoot SDK streaming mode analyzes feeds in 1-second clips for rapid threat detection, then triggers an extended analysis window whose snapshots are batched (3–10 per 10-second window) and fed into Google Gemini 2.5-flash to generate AI incident timelines with state-change tracking and confidence scoring.

- Engineered a full-stack real-time alert system using WebSocket snapshot ingestion, SSE broadcast to dispatcher dashboards, and Haversine-based geospatial clustering that automatically groups CCTV incidents within a 50-meter radius and 1-hour time window, with LiveKit WebRTC for sub-second latency video streaming to dispatchers.

- Designed a dispatcher dashboard with an interactive Leaflet map, live CCTV feed monitoring, and AI-generated event timelines, backed by a Bun + Express.js API with PostgreSQL (Drizzle ORM) and full TypeScript across 4 database tables and 7 custom React hooks.

## Technical Skills

**Languages & Frameworks:** Python, Java, C, Assembly, JavaScript, HTML, CSS, C#, Lua, React, Flask, Django, SQL
**Tools & Technologies:** GitHub, Git, PyTorch, NumPy, Pandas, Google Colab, WordPress, Unity, Linux, Docker
**Interest:** Soccer, Geoguessr, Roblox Development, Minecraft, Pokemon, and Cycling
