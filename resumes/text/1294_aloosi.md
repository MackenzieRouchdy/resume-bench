# Ahmad Al-Aloosi

[linkedin.com/in/aloosi](https://linkedin.com/in/...) | [github.com/aloosi](https://github.com/...)

## Professional Summary

- Computer science graduate with project-based backend experience in Go, SQL, and modern web stacks.
- Built end-to-end systems involving REST APIs, relational data modeling, authentication, and admin tooling.
- Professional background in data analytics, delivering automated KPI pipelines and high-usage dashboards.

## Education

### Toronto Metropolitan University — Bachelor of Science in Computer Science (Sep. 2019 – May 2025)

Toronto, ON

## Technical Skills

- **Languages**: Go, Python, SQL, JavaScript
**Backend**: Gin, Flask, REST APIs, JWT, RBAC
**Data**: PostgreSQL, Snowflake, Data Modeling
**Cloud & DevOps**: AWS (EC2, RDS, S3, Lambda), Docker, Kubernetes

## Experience

### Parental Leave (Oct. 2025 – Present)

### Data Analytics Engineer — Signify Lighting (Aug. 2023 – Oct. 2025)

Markham, ON

- Automated KPI tracking for rebate disputes, improving resolution rates by **33% QoQ** and reducing exposure tied to processing errors (estimated risk impact **$615M**).
- Developed and maintained an enterprise **Order Intake Power BI dashboard** ranked in the **top 0.2%** of organizational usage (13 of 6,505 reports).
- Optimized Snowflake queries and data models, reducing Power BI load times for N.A. sales dashboards by **45 minutes**.
- Designed and deployed cross-departmental KPI dashboards used by sales, supply chain, and finance teams.

## Projects

### Travel Agency Reservation System | Go, React, AWS

- Built a full-stack reservation system with a Go (Gin) backend and React frontend, supporting concurrent booking requests and real-time status updates.
- Implemented RESTful APIs and deployed the service on AWS EC2 with a Postgres-backed data layer.
- Added Redis-based caching using a cache-aside pattern, reducing repeated database queries and improving response times.
- Used k6 to load-test key endpoints and validate stable performance under simulated concurrent users.

### BrightPixel Online Service Store Platform | Go, Next.js, PostgreSQL

- Designed and built a **full-stack e-commerce platform** with a Go (Gin) backend and Next.js frontend, implementing **50+ RESTful API endpoints** across **8 core domains** including products, orders, payments, reviews, stores, delivery, and authentication.
- Architected a **PostgreSQL relational schema with 15+ tables**, supporting multi-store inventory management, order lifecycles, and transactional payment workflows.
- Implemented **JWT-based authentication and role-based access control (RBAC)**, securing admin-only endpoints and supporting concurrent user sessions.
- Built an **admin dashboard** for product catalog management, order fulfillment, payment processing with discount codes and gift cards, and review moderation across multiple store locations.
- Wrote **unit and integration tests using testify**, validating authentication flows and critical business logic to ensure API reliability.

### Alexa Brown Noise Skill | Python, Alexa ASK SDK, AWS (Lambda, S3, Budgets)

- Engineered a voice-activated Alexa Skill using **Python** and the **ASK SDK** to provide high-fidelity brown noise streaming with integrated play/pause/resume functionality.
- Deployed a serverless backend on **AWS Lambda** to process custom intents and manage skill session states, maintaining a **sub-500ms execution latency**.
- Optimized audio delivery by hosting assets on **AWS S3**, ensuring high-availability and low-latency streaming for concurrent Alexa devices.
- Implemented proactive **AWS Budgeting and billing alarms** to monitor resource consumption, successfully maintaining **100% cost-efficiency** within the Free Tier thresholds.
- Managed end-to-end integration between the Amazon Developer Console and Lambda APIs, including secure IAM role configuration and endpoint validation.
