# Toheeb Eji

[LinkedIn](https://linkedin.com/in/toheebeji) | [GitHub](https://github.com/twitocode) | [Portfolio](https://toheebeji.com)

## EDUCATION

**McMaster University** | Hamilton, ON | **Sep. 2025 - Expected Apr. 2029**
*B.A.Sc. in Computer Science, Minor in Statistics - 3.78 GPA*
*Relevant Coursework: Data Structures & Algorithms, Computer Architecture, Discrete Mathematics, Linear Algebra, Probability & Statistics*

## EXPERIENCE

**Software Developer** | **Google Developer Group** (*Sentinel*) | [GitHub](https://github.com/DSC-McMaster-U/sentinel) **Sep. 2026 - Present**

- Built the standalone **MCP** server for Sentinel in **Python** with a lifespan-managed **GitHub API** adapter and injectable HTTP transport for deterministic offline testing.
- Implemented MCP tools for agentic PR security reviews (**Pydantic** schema normalization and ToolError handling), validated with **pytest** unit tests.

**Web Developer** | **McMaster Computer Science Society (CSS)** | **Sep. 2026 - Present**

- Developed and maintained the society's public web platform in **Next.js**, **React**, and **TypeScript**, refactoring core UI components and data schemas for maintainability and extensibility.
- Improved cross-browser consistency and responsive mobile layouts in **Tailwind CSS**, while standardizing code formatting and repository tooling across team pull requests.

## PROJECTS

**Sift** | *Go, React, TypeScript, SQLite* | [GitHub](https://github.com/twitocode/sift) **Jul. 2026 - Aug. 2026**

- Built a search engine in **Go** crawling 500k pages in ~30 min (256 spiders) and indexing in ~3 min; cut a 20k-URL crawl by ~70% (~7 to ~2 min) via a cooldown **min-heap** frontier and **DNS negative cache**.
- Scaled indexing to 500k pages and cut indexer RAM from 7 GB to 2 GB by replacing full-table loads with batched parallel workers and **optimizing Go struct alignment and field sizes.**
- Eliminated duplicate URLs and near-duplicate HTML pages from scratch using a custom **bitset Bloom filter** (**xxh3** double hashing) and asynchronous **SimHash fingerprinting** with **union-find clustering**.
- Built a **memory-mapped** binary inverted index and a **Top-K min-heap** **BM25** ranker with Snowball stemming and token-coverage scoring.

**Serene** | *React, Next.js, TypeScript, Tailwind CSS, C#, ASP.NET Core, PostgreSQL* | [GitHub](https://github.com/twitocode/serene) **Jul. 2025 - Jan. 2026**

- Built and deployed a full-stack mental health platform for McMaster students using **Next.js**, **ASP.NET Core**, **Entity Framework Core**, and **PostgreSQL** on **Vercel** and **Railway**.
- Personalized resource recommendations via a custom **RAG pipeline** over **pgvector** using cached **Qwen3** embeddings on **OpenRouter**, and automated daily prompts with **Google Gemini** and Quartz.NET.
- Automated build and regression checks with **GitHub Actions CI pipelines** running **xUnit** backend tests, **React Testing Library** unit tests, and **Playwright** E2E flows with MSW mocking.

**Waypoint** (**DeltaHacks 12**) | *TypeScript, React, Tailwind CSS, Mapbox GL JS, Docker* | [GitHub](https://github.com/twitocode/deltahacks-2026) **Jan. 2026**

- Built the **React**, **TypeScript**, and **Mapbox GL JS** 3D visualization client with **TanStack Query** to render predictive search-and-rescue probability heatmaps and 12-hour forecast intervals in real time.
- Defined the frontend–backend API contract for time-stepped heatmap payloads, built interactive map tooltips and loading states, and containerized the **FastAPI** backend with **Docker** for **Google Cloud Run**.

## TECHNICAL SKILLS

**Languages:** Go, C#, TypeScript, JavaScript, Python, SQL, HTML/CSS, Java
**Frameworks:** React, Next.js, ASP.NET Core, EF Core, FastAPI, Tailwind CSS
**Libraries:** MCP, Pydantic, pgvector, Playwright, xUnit, pytest, Zod, Zustand, shadcn/ui, Mapbox GL JS
**Developer Tools:** Git, GitHub Actions, Docker, PostgreSQL, SQLite, Google Cloud Run, Vercel, Railway
