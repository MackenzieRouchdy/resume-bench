# Jameson Zeller

Champaign, Illinois | [linkedin.com/in/jameson-zeller](https://linkedin.com/in/jameson-zeller/) | [github.com/imjamesonzeller](https://github.com/imjamesonzeller)

## Education

### University of Illinois at Urbana-Champaign — Bachelor of Science in Mathematics & Computer Science; Minor in Business (Aug. 2024 – Dec. 2027)

Champaign, Illinois

- 3.91 GPA; Dean's List; Elsie Thomas Fraser Award (given to only one Math Department student per year)
- **Coursework**: Data Structures, Algorithms, Systems Programming, Computer Architecture, Cloud Networking

## Experience

### Fusion Plane — Software Engineer (Part-Time) (Aug. 2026 – Dec. 2026)

Remote

- Designed a provider-agnostic LLM gateway in C# .NET with a unified request/response schema across OpenAI, Anthropic, and self-hosted models, **supporting 5 providers** behind one API, with retry logic
- Built prompt versioning with dynamic variable injection and role-based access controls per organization, decoupling prompt changes from application deploys

### Hudl — Software Engineering Intern (May – Aug. 2026)

Lincoln, NE

- Shipped @-mentions, reactions, and comment permissions in React Native to **300,000+ teams** on Performance Core through a feature-flagged progressive rollout, supporting Hudl's migration of coaches to its newer platform
- Built a **GraphQL subscription** that took mobile comments from updating only after an app refresh to live, real-time updates, enabling live-commenting for in-game sideline use on Performance Core
- Extracted comment logic duplicated across React and React Native into a shared package (10+ functions, 25+ types)
- Merged **25+ PRs**, including **5+ bug fixes**, and reviewed squad code after starting with no frontend experience, using Claude Code and OpenSpec for spec-driven planning

### AthXcel — Software Engineering Intern (May 2025 – May 2026)

Remote

- Designed a queue-based Azure pipeline (frame extraction, AI tagging) that delivers AI insights on athletic videos
- Built a pre-release AI chat assistant (C# .NET, React/TypeScript, SQL Server) that answers personalized questions using athlete stats and guides users through the app
- Designed a tool-calling framework exposing 12 app functions to the LLM, routed through an AI gateway that replaced direct LLM calls and became the foundation for Fusion Plane
- Cut OpenAI token usage by **25%** by restructuring prompts and trimming context, lowering API costs

## Projects

### [Tasklight](https://github.com/imjamesonzeller/tasklight-v3) (macOS Productivity App) (2025)

- Built a Spotlight-style task capture app in Go and React (Wails) that turn natural-language input into structured Notion tasks via OpenAI, with global shortcuts, Notion OAuth, and Keychain token storage
- Built a Sprint Boot proxy with per-user quotas and key abstraction, so users can bring their own OpenAI key or use a rate-limited shared key without exposing secrets client-side

### [UIUC Note Share](https://github.com/imjamesonzeller/uiucnoteshare) (2025)

- Built a REST backend for sharing class notes, with Microsoft OAuth, JWT authentication, and direct PDF uploads to Cloudflare R2 through presigned URLs
- Archicted an upload moderation pipeline that screens for malware (ClamAV), explicit images (AWS Rekognition), and blocked terms and quarantines failures, plus Redis-backed rate limiting

## Technical Skills

- **Languages**: TypeScript & JavaScript, Java & Kotlin, C#, Python, C++, C
**Frameworks & Tools**: React, React Native, Redux, RTK Query, .NET, Spring Boot, GraphQL, Azure, PostgreSQL, Docker, Linux, Git, Claude Code, Agentic Coding
