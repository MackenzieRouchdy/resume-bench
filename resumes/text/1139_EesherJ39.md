# Eesher Janda

[eesherj.com](https://eesherj.com) | [github.com/EesherJ39](https://github.com/EesherJ39) | [linkedin.com/in/eesherjanda](https://www.linkedin.com/in/eesherjanda/)

## Education

### University of Guelph — Bachelor of Computing in Computer Science | Minor in Business (Expected April 2028)

Guelph, ON

**Coursework:** Data Structures & Algorithms, Operating Systems, Distributed Systems, Software Engineering
**Honours:** Dean's Honour List (Fall 2024, Winter 2025)

## Experience

### Codentrel — Software Engineering Intern (May 2026 - Aug 2026)

Mississauga, ON

- Contributed to the development of a custom CRM with a React reporting dashboard for Codentrel's workforce operations platform, automating recurring reports that saved **10 staff hours per week**.
- More than doubled the CRM's reporting capacity **from 8 to 18 requests per second** and halved response time **from 12 to 6 seconds** by removing duplicate PostgreSQL queries.
- Reduced refresh time for the CRM's reporting dashboard by 98%, **from 30 seconds to under 500 ms**, by replacing periodic checks with live updates powered by WebSockets and Redis.
- Resolved **50+ issues reported during beta testing**, fixing interface and data-loading problems and adding drill-down reports, date filters, and CSV exports for self-service reporting.
- Built a CI quality gate with 60+ Playwright suites in GitHub Actions and automated AWS ECS deployments, preventing **2 confirmed production defects** while maintaining full coverage of released dashboard features.

### Google Developer Groups on Campus - University of Guelph — Volunteer and Workshop Mentor (Sep 2024 - Present)

Guelph, ON

- Expanded access to hands-on web-development training for **approximately 100 participants across 10 workshops** by coordinating sessions covering frontend development, APIs, GitHub, and deployment.
- Guided **5 participants** through building and deploying personal portfolio websites, providing live debugging and one-on-one support in HTML, CSS, JavaScript, GitHub, and Firebase.

## Projects

### [TriageCI](https://github.com/EesherJ39/TriageCI) — TypeScript, Node.js, SQLite, Docker (2026)

- Built a CI reliability platform that flags unreliable tests and recurring regressions before release.
- Achieved **100% detection of 5 seeded flaky tests and 3 recurring regressions** across three benchmark runs by analyzing GitHub and JUnit test history with TypeScript, Node.js, and SQLite.
- Processed **375,000 test results with zero processing failures** at more than 12,000 results per second by combining authenticated webhooks, duplicate-event protection, and controlled background processing.

### [RaftKV](https://github.com/EesherJ39/raft-kv) — Java, C11, JNI, Python, Docker (2026)

- Built a fault-tolerant key-value database that elects a leader and replicates writes during server failures.
- Kept all three nodes consistent through **1,000 simulated failures** and passed **all 13 protocol and consistency checks** by using the Raft leader election algorithm and requiring a majority of nodes to confirm each read and write.
- Restored service in **186 ms** after terminating the active leader in a live three-process cluster, then verified automatic re-election, post-failure writes, and restart catch-up.

### [SyncLab](https://github.com/EesherJ39/SyncLab) — C#, ASP.NET Core, React, TypeScript, WebSockets (2026)

- Built an end-to-end encrypted collaborative editor using a CRDT to merge real-time and offline changes on reconnect.
- Verified **30,000 encryption and decryption operations with zero mismatches** by automatically comparing each result with the original data.
- Delivered **20,000 real-time messages across five clients** using persistent WebSocket connections, completing local tests in **about 135 ms** with no messages missing, duplicated, or out of order.

## Technical Skills

Languages | Python, C, C++, Java, C#, TypeScript/JavaScript, SQL

Frameworks & APIs | React, ASP.NET Core, Node.js, REST APIs, WebSockets

Testing & Delivery | Jest, Playwright, Vitest, GitHub Actions (CI/CD), AWS ECS, Docker, Git

Data & Systems | PostgreSQL, SQLite, Redis, Prometheus, Linux/Unix, CMake
