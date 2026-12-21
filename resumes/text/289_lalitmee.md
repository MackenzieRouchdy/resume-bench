# Lalit Kumar

**Senior Software Engineer**

[lalitkumar.meena.lk@gmail.com](mailto:lalitkumar.meena.lk@gmail.com) | +91 9712618438 | Bangalore, IN

- **GitHub**: [lalitmee](https://github.com/lalitmee)
- **LinkedIn**: [lalitmee](https://www.linkedin.com/in/lalitmee)
- **Twitter**: [lalitmee](https://x.com/lalitmee)

## Summary

Senior Software Engineer with 8+ years of experience building web platforms and leading frontend delivery. Responsible for Nysaa's web customer journey and architecture, spanning micro-frontends, edge routing, marketing integrations, and attribution. Experienced in building developer automation with agentic AI tools and diagnosing issues across web, mobile, and API boundaries.

## Experience

### SDE-III (previously Senior Software Engineer, SDE-II) — Nykaa (2024-02 – Present)

Promoted to SDE-III in April 2026. Independently own Nysaa's web frontend from homepage and product discovery through checkout and post-order experiences.

- Delivered product-variant, cart-merging, and cart-stability improvements across the customer journey.
- Architected navigation between micro-frontends using Akamai and Kong API Gateway; implemented an Akamai EdgeWorker and property rules for visitor prioritization.
- Designed configurable Tabby and Tamara BNPL components using CDN-served remote configuration consumed during SSR, enabling installment-option changes without rebuilding or redeploying micro-frontends.
- Implemented GTM, Google Analytics, Meta, Snapchat, TikTok, and Criteo integrations across the marketing and measurement stack.
- Built order-attribution tracking from URL UTM capture and browser persistence through purchase events and BigQuery; automated daily emailed Looker Studio reports.
- Diagnosed an iOS production API failure and proposed removing an unsupported Accept-Language header at Kong; traced a desktop-to-mobile URL/query-parameter mismatch affecting native app journeys.
- Built and shared AI-assisted workflows for micro-frontend detection, server startup and restart, package linking and unlinking, and switching between local and CDN remote configurations.

### Software Development Engineer 2 — Quartic.ai (2023-04 – 2023-12)

- Delivered enterprise platform features with React, Redux, GraphQL, and PatternFly, including LDAP administration and a virtualized user table with sorting and multi-selection.
- Reworked analytics workflows with React Hooks, Context API, and GraphQL; added feature documentation and test coverage.

### Senior Software Engineer / Frontend Lead — KoineArth (2019-08 – 2023-03)

- Led frontend delivery for B2B blockchain and NFT products using React, Next.js, REST APIs, and reusable Material UI components; mentored junior engineers.
- Delivered global search for NFTs and creators, and transactional email templates for orders, invoices, and shipments using lit-html and Puppeteer.

### Software Engineer — Cognitive Clouds (2018-06 – 2019-07)

- Built production UI components with React and Angular, resolved application bugs, and improved performance across live projects.

## Education

- **Indian Institute of Information Technology (IIIT), Vadodara** — B.Tech. Information Technology (2014-07 – 2018-05)

## Skills

- **Web Engineering**: JavaScript, TypeScript, React, Next.js, Redux, Angular, HTML/CSS
- **Architecture & APIs**: SSR, caching, micro-frontends, monorepos, REST APIs, GraphQL, remote configuration
- **Edge & Delivery**: Akamai properties and EdgeWorkers, Kong API Gateway, AWS, Docker, Jenkins, CI/CD
- **Analytics & Martech**: GTM, GA4, BigQuery, Looker Studio, UTM attribution, Meta, Snapchat, TikTok, Criteo
- **Developer Tooling**: Cursor, Codex, ChatGPT, Bash, Git, GitHub, Git worktrees, tmux, npm package workflows, Linux
- **Testing & UI**: Jest, Vitest, React Testing Library, Material UI, PatternFly
- **Project Stack**: Node.js, Hono, Vite, Atlassian OAuth, browser File System Access API, IndexedDB, CodeMirror, Mermaid

## Projects

### [Markdown Previewer](https://github.com/lalitmee/markdown-previewer)

React · Vite · CodeMirror · IndexedDB · Mermaid | Browser-based Markdown reader and editor

- Built recursive folder browsing, document-content search, a split editor with live preview, and saves to the original local file.
- Integrated Mermaid diagrams, syntax highlighting, relative local images, and sanitized rendering; persisted recent file handles in IndexedDB without uploading document contents.

### [Jira Assistant](https://github.com/lalitmee/jira-assistant)

React · Hono · Atlassian OAuth · Docker | Local-first Jira Cloud worklog auditor

- Built month and week calendars, date-range selection, daily totals, and worklog and estimate details.
- Implemented Atlassian OAuth integration and a Hono API for session handling and Jira requests; supported persistent local sessions and Docker-based deployment.
