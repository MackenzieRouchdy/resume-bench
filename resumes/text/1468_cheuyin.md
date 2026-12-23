# Yin (Stanley) Cheung

Vancouver, BC | github.com/cheuyin | stanleycheung.com

## Education

### University of British Columbia — B.Sc. Computer Science, Minor in Commerce | Average 88% (Expected November 2027)

Vancouver, BC

- **Awards:** Dean's List (2023, 2025); Charles & Jane Banks Scholarship (2024)

## Experience

### CPSC 310 Teaching Assistant — University of British Columbia | TypeScript, Mocha, Chai, Express.js, Node.js (September 2026 – December 2026)

Vancouver, BC

- Lead two weekly 2-hour labs for ~60 students on OOP design patterns, cohesion and coupling, TDD with Mocha and Chai, and the design of large full-stack systems.
- Hold my own weekly 2-hour office hour and help students debug project code in lab and on Piazza, walking through design, testing, and implementation issues.

### Software Engineer Intern — VoltSafe Inc. | TypeScript, Express.js, PostgreSQL, AWS, React (January 2024 – July 2024)

Vancouver, BC

- Built an internal admin dashboard from scratch in React with AWS Cognito, enforcing TOTP multi-factor authentication and role-based access control across protected routes.
- Built an S3-backed file API for a marina management app so document and image uploads did not go through the app server.
- Cut the marina app JS bundle 22% by pruning unused static assets after a Lighthouse pass.
- Dockerized a Prometheus monitoring service for CPU, RAM, and disk on 7+ EC2 web and database servers; the React client polled a REST API with React Query.
- Used Atlassian Jira and Confluence to manage day-to-day tasks and documentation, and developed new features on a 2-week Agile sprint cycle.

## Projects

### CreateYourStory.ai | Python, FastAPI, React, PostgreSQL ([GitHub](https://github.com/cheuyin/createyourstory.ai)) (June 2026 – September 2026)

- Built a FastAPI background-job pipeline for LLM and image generation with persisted job status so the React client could poll instead of blocking on one long request.
- Validated model output as a Pydantic story graph (nodes, choices, endings) before saving, so broken generations failed closed instead of writing junk to PostgreSQL.
- Added JWT/Argon2 auth, guest sessions, and ownership checks so saved stories stayed private to their owner.

### UBC Course Explorer | TypeScript, React, Express.js ([GitHub](https://github.com/cheuyin/ubc-course-explorer)) (June 2026 – July 2026)

- Built a React and Express app over 64,000+ UBC course sections across 189 departments, with grade-trend charts, instructor profiles, and a campus room finder.
- Implemented a JSON query language with nested AND/OR/NOT, wildcards, and GROUP-BY aggregations, plus field-level validation, covered by 100+ integration tests.

### AutoDater | TypeScript, Obsidian API ([Plugin](https://community.obsidian.md/plugins/autodater)) (May 2025 – July 2026)

- Shipped an Obsidian community plugin that writes Created/Updated dates into note frontmatter (1,000+ downloads).
- After a Reddit post (~33k views), added date-format options, folder exclusions, and renameable property labels from user feedback; a 6-second debounce avoids extra writes while typing.

### Local AI Coding Agent | Python, Gemini API ([GitHub](https://github.com/cheuyin/ai-agent-python)) (May 2026 – June 2026)

- Built a Gemini agent loop that calls sandboxed file tools (read, write, run, delete) for up to 20 rounds until the task finishes.
- Validated every file-tool path against the working directory and rejected any that would escape it, so a bad tool call could not reach the rest of the filesystem.

### Pathfinding Visualizer | TypeScript, React, HTML5 Canvas ([Demo](https://cheuyin.github.io/pathfinding-visualizer/)) (August 2024 – June 2025)

- Built a TypeScript/React visualizer for Dijkstra, A*, and DFS, plus recursive-backtracking maze generation.
- Rewrote grid rendering from React DOM to HTML5 Canvas with requestAnimationFrame, cutting redundant renders 86% (115k to 16k) and raising frame rate from 7 to 60+ FPS.

## Skills

- **Languages:** Python, TypeScript, SQL
- **Frameworks:** FastAPI, Express.js, React
- **Other:** PostgreSQL, Docker, AWS, Prometheus, Linux, Git
- **Agentic coding:** Cursor, Claude Code, MCP
- **Certifications:** AWS Certified Cloud Practitioner
