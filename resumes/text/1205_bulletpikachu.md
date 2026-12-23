# David Kim U.S. Citizen

[linkedin.com/in/david-kim-9a6a2927b/](https://www.linkedin.com/in/david-kim-9a6a2927b/) | [github.com/bulletpikachu](https://github.com/bulletpikachu)

## Education

### University of California, Irvine — Bachelor of Science in Software Engineering (Sept. 2026 – Expected June 2028)

Irvine, CA

### De Anza College — Coursework in Computer Science (Sept. 2025 – June 2026)

Cupertino, CA

### Emory University — Coursework in Computer Science (Aug. 2024 – June 2025)

Atlanta, GA

## Projects

### [ttrm2mp4](https://tu.bulletmaji.me/) | Electron, C++, Metal, Direct3D 11, Node.js, SQLite, FFmpeg (Nov 2026)

- Built an offline TETR.IO replay renderer that processed a **186-second** match in **17.8 seconds** on Apple M3 Pro (**10.4× real time**) using Metal rendering and GPU-side NV12 conversion.
- Achieved **7.2× real time** on an NVIDIA RTX 2060 using parallel Direct3D 11 rendering and NVENC hardware H.264 encoding.
- Built a Discord bot front end with a persistent SQLite render queue, per-user limits, and SHA-256 replay deduplication that returns cached renders instantly.
- Kept videos under Discord's embed limit by computing bitrate from match length and stepping down to 720p/30 fps, served from a self-hosted media server with HTTP range requests for seeking.

### [BulletTCG](https://tcg.bulletmaji.me) | Python, Flask, NumPy, SQLite, Google AI Studio (Oct. 2026 – Present)

- Built and deployed a trading card search engine that uses Gemini Embedding 2 to match text and photo queries against **54,542 card images** across **625** sets, embedding a photo query in **~500 ms**.
- Built a SQLite-backed vector index that ranks all **3,072-dim** vectors by exact NumPy cosine similarity in **16 ms** per query, with a query-embedding cache that saves **~300 ms** on Gemini calls on repeat searches.
- Added collections, live pricing, public sharing, CSV and image exports, CSRF protection, IP-based rate limiting, account and collection quotas, and secure image proxying.

### [LLM Discord Harness](https://github.com/bulletpikachu/nabemono) | Python, discord.py, Gemini API, Docker, SQLite (May 2026 – Present)

- Deployed a discord bot LLM harness **24/7** to a UCI club Discord server with **100+ members**, self-hosted on a home server tunneled to a VPS running a Sub2API gateway and a Caddy reverse proxy for a password-protected admin dashboard.
- Designed an image pipeline that lets a text-only response model reason about images: Gemini captions each image in the background, swaps the caption into the prompt, and answers follow-up questions about one image on demand as a tool-call.
- Designed an autonomous-reply system where a decision model scores whether the bot should respond to a conversation, gated by confidence thresholds, quiet-window timers, and race checks.
- Built a Canvas LMS integration delivering per-timezone daily assignment digests, with feed URLs encrypted at rest and stale-cache fallback when Canvas is unavailable.

## Experience

### Camp Counselor — California Youth Symphony (July 2024 – August 2026)

Palo Alto, California

- Created a lightweight real-time messaging app using Node.js and WebSockets, designed to be hosted on an offline local network to allow instant internal communication in an internet-dead forest.
- Designed, organized, and led daily recreational and social activities for **100+ high school musicians**, serving as the primary source of engagement outside rehearsals.

## Technical Skills

- **Languages**: Java, Python, JavaScript, TypeScript, SQL, HTML/CSS
**Frameworks**: React, Next.js, Node.js, Flask
**Developer Tools**: OCI, Git, Github Actions, Docker, Docker Compose, Linux, Caddy
**Interests**: Classical music, French horn, modern Tetris, my three cats
