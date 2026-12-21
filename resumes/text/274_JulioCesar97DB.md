# Julio César Díaz

**Software Engineer, Frontend**

[juliocesar97db@gmail.com](mailto:juliocesar97db@gmail.com) | +1 561-543-5788 | <https://www.juliocesardb.com> | West Palm Beach, Florida, US

- **LinkedIn**: [juliocesardb](https://www.linkedin.com/in/juliocesardb/)
- **X**: [juliocesardb_](https://x.com/juliocesardb_)
- **GitHub**: [JulioCesar97DB](https://github.com/JulioCesar97DB)
- **Instagram**: [juliocesardb97](https://www.instagram.com/juliocesardb97/)

## Summary

I'm a software engineer specializing in frontend, with six years of building web apps in React, Next.js, and TypeScript. I usually start from an empty repo and stay through launch: authentication, role-based dashboards, internationalization, and load times. When a feature needs it, I work on the FastAPI, Node, and Postgres side too.

## Experience

### Software Developer — ConsumrBuzz (2025-10-07 – Present)

Business intelligence dashboard for managing business listings, with automated publisher scanning and analytics reporting. Leading the frontend and contributing to the backend.

- Designed a layered data flow (TanStack Query → Server Actions → data-access layer → FastAPI) that keeps Kinde Auth tokens on the server
- Built role-based access for 8 roles across the Admin, Agency, and SMB dashboards
- Added English, Spanish, and French with next-intl
- Built FastAPI REST APIs for listings, analytics, and authentication, integrated the Google Business Profile API, and deployed the services in Docker on Railway

### Frontend Developer — Second Window (2024-10-25 – 2025-10-03)

Frontend work for an AI education service (Turing Dream) and a multi-cloud architecture designer.

- Built a drag-and-drop multi-cloud architecture designer (React, XYFlow) that deployed to AWS, Azure, or GCP through Terraform, with live cost estimates; it never reached production
- In the designer, each cloud resource was its own node type with its own configuration, nested several levels deep
- Integrated Azure AD SSO and Stripe subscription billing with webhook handling

### Web Developer — Freelance (2024-03-01 – 2024-10-20)

Built the frontend of a sports betting platform with a team, from the first build to launch.

- Built a React SPA with live odds updates across multiple sports
- Set up an AWS Amplify CI/CD pipeline with a preview environment for each branch
- Wrote tests with Jest and React Testing Library and kept Lighthouse performance scores at 90+

### Web Developer & IT Specialist — Legacy BHC (2023-01-15 – 2024-03-04)

Built internal tools for a behavioral healthcare company and administered its IT systems.

- Built certification tracking, vacation scheduling, and onboarding modules with Next.js and MongoDB
- Built responsive React components from Figma designs
- Managed AWS deployments and maintained Windows Server and Active Directory

### Web Developer & IT Specialist — ETECSA (2019-09-02 – 2021-12-12)

Built internal web applications for Cuba's national telecommunications company.

- Built a phone line transfer management system that replaced a manual workflow
- Built an employee feedback and evaluation platform with a React frontend and a Django REST API
- Connected the frontend apps to existing internal systems and legacy databases

## Education

- **Universidad Central Marta Abreu de Las Villas (UCLV)** — Bachelor Software Engineering (2016-09-03 – 2021-12-12)

## Projects

### ConsumrBuzz SaaS - Business Intelligence Dashboard

SaaS platform for managing business listings, with automated publisher scanning, analytics, and role-based dashboards for each tenant. The backend is FastAPI, deployed on Railway.

- Led the frontend from the first commit with Next.js 15, React 19, TypeScript, and Tailwind v4
- Layered data flow: TanStack Query → Server Actions → data-access layer → FastAPI, with auth tokens kept on the server
- Role-based dashboards for 8 user roles across Admin, Agency, and SMB tenants
- English, Spanish, and French with next-intl, and automated publisher scanning
- FastAPI REST APIs in Docker on Railway, and a Google Business Profile API integration for listing sync

### BookEasely

Cross-platform appointment-booking SaaS for small and medium businesses. Clients discover businesses, browse services, pick a worker, and book online, while owners manage their profile, services, staff, and schedule from both web and mobile.

- A Next.js 16 / React 19 web app and an Expo SDK 54 / React Native mobile app sharing one Supabase backend
- Phone OTP sign-in via Twilio plus Google OAuth, with role-based access for clients, business owners, and workers
- Real-time availability and booking on Supabase (Postgres, RLS, Realtime), with a Postgres exclusion constraint that prevents double booking
- SMS reminders and push notifications through Twilio and Expo Push, sent by scheduled Edge Functions

### ReviewBoost

Review-management platform for local businesses — collect more Google reviews through QR codes and trackable request links, reply with AI-assisted responses, and monitor reputation from a single dashboard across web and mobile.

- A Next.js 16 web app and an Expo React Native mobile app on a shared Supabase backend with a 12-table schema under row-level security
- Google Business Profile OAuth to sync reviews and post replies to Google
- Trackable review-request links and QR codes that open the business's Google review page
- AI-suggested replies (OpenAI) and a pg_cron job that syncs reviews every 30 minutes

### Turing Dream

AI education service built as two production web apps, a public platform and an internal admin panel, with multi-role access and subscription billing.

- Built two production React apps, a public platform and an admin panel, for an AI education service
- Implemented multi-role sign-in with Azure AD and Stripe subscription billing linked to accounts and users
- Led the UI development, API integration, and frontend architecture

### [Professional Portfolio](https://www.juliocesardb.com)

Personal portfolio and resume site.

- Built with Astro as a static site, with a 100 Lighthouse performance score
- Light and dark themes that follow the system and can be pinned from the top bar
- Responsive layout, and a resume page that prints to the downloadable PDF

### Cloud Infrastructure Designer

Visual tool for drawing cloud architectures across AWS, Azure, and GCP, estimating their costs, and deploying them through Terraform. Built at Second Window; it never reached production.

- Drag-and-drop canvas built with React and XYFlow
- Live cost estimates across AWS, Azure, and GCP
- Azure AD SSO and Stripe subscription billing
- Zustand state for nested multi-resource architecture graphs

### BetHomeWeb

Sports betting platform with real-time odds and live match tracking. Built the frontend with a team and set up its AWS Amplify deployment.

- React SPA with live odds updates and multi-sport category support
- Automated AWS Amplify CI/CD pipeline
- 95% test coverage with Jest and React Testing Library
- 90+ Lighthouse performance score with sub-2s load times

### Employee Management Suite

Internal HR platform for certification tracking, vacation scheduling, and employee onboarding across multiple healthcare facilities.

- Next.js application with a MongoDB backend, used by 200+ employees
- Replaced spreadsheet-based certification tracking and vacation scheduling
- Built from Figma designs, with role-based access control

### Telecommunications Management System

Internal platform for managing phone line transfers and employee evaluations for Cuba's national telecom provider.

- React frontend on a Django REST API backend
- Used by 10,000+ people a day across regional telecommunications offices
- Replaced a manual phone line transfer workflow

## Languages

- English — Highly Proficient
- Spanish — Native Speaker
