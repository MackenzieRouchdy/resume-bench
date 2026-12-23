# Tommy Ghaly

[email redacted] · [phone redacted] · [linkedin.com/in/tommyghaly](https://linkedin.com/in/tommyghaly) · GitHub: TommyGhaly

---

## Education

**Northeastern University** — Boston, MA
*Bachelor of Science in Computer Science and Mathematics; GPA: 3.96* | Expected May 2029
- **Relevant Coursework:** Algorithms & Data Structures, Linear Algebra, Object-Oriented Design, Discrete Structures, Multivariable Calculus, Number Theory, Differential Equations, Programming in C++, Database Design
- **Awards:** Dean's List (Fall 2025, Spring 2026)

**Advanced Math and Science Academy Charter School** — Marlborough, MA
*GPA: 4.51/5.0* | August 2021 – May 2025
- **Awards:** AP Scholar with Distinction, AMSA Computing Award, Honor Roll with Distinction

---

## Experience

**Undergraduate Research Assistant** | Northeastern University
*Advisors: Prof. Paul Chiou & Prof. Mikhail Oet* | May 2026 – Present
- Conducting research on **financial contagion and cross-sector spillovers**, analyzing how systemic risk propagates across markets under faculty supervision

**Technical Support Specialist** | St. Philopater & St. Mina Coptic Orthodox Church
*Volunteer* | April 2024 – Present
- Maintain **AV infrastructure** for 450+ congregants and developed **full-stack software systems** including a Firebase-synced bulletin web app with Telegram bot integration and PDF export, supporting weekly operations and 300+ remote viewers

---

## Projects

**SPSM Website & Shared Backend** | *Next.js · TypeScript · Firebase · Cloud Functions* | August 2026 – Present
- Rebuilding **spsmwayland.org** off Wix onto Firebase as an **npm-workspaces monorepo**, with a `shared` package that owns every Firestore path, role tier, and document schema and is consumed by both the static-exported Next.js site and Cloud Functions
- Implemented **build-time content reads** per feature, runtime configuration out of Firestore, and **security rules tested against the Firebase emulator**
- Built a **credential-scope verifier** that proves every key works and is correctly scoped, plus a **Square payments seam** behind a provider interface; livestream archive refreshes daily, with a companion **PWA** in progress

**Weekly Announcements** | *React · Firebase · Telegram Bot API* | 2024 – Present
- Built a **Firebase-synced web app** for composing and publishing weekly parish announcements, supporting weekly operations for 450+ congregants and 300+ remote viewers
- Shipped a **preset library**, a responsive **presentation slideshow** for in-church display, **PDF export**, and **Telegram bulletins** that re-publish by editing messages in place

**Taksis Mobile App** | *React Native (Expo) · Firebase · Python* | April 2024 – Present
- Developed and deployed a **full-stack cross-platform mobile app** (iPhone, iPad, Android) serving 500+ users across 5 congregations under a registered 501(c)(3)
- Engineered an **AI-powered scheduling engine** with complete admin allocation control, automating deacon responsibility assignment across weekly liturgical services
- Built **personalized push notification pipelines** reducing absenteeism by **57%**, a **secure attendance system** with weekly analytics, and donation tracking
- Implemented a **Pascha liturgical scheduler** with bilingual Coptic/English assignments, **license plate OCR** traffic management, and a **Firestore superAdmin dashboard** with granular organizational control

**Hardware Network Latency Analyzer** | *STM32 (C) · W5500 · Oracle Cloud* | April 2026 – May 2026
- Built an **embedded hardware timestamper** on STM32 NUCLEO-F446RE using W5500 EXTI voltage interrupts to timestamp UDP packet arrivals with **11ns accuracy**, bypassing OS scheduling jitter entirely
- Deployed a **persistent telemetry backend** on Oracle Cloud (Always Free) logging measured round-trip latencies averaging **15µs**, with live jitter and latency stats displayed on an SSD1306 OLED

**Real-Time Stochastic Option Valuator** | *C++ · Python* | July 2025 – October 2025
- Engineered a **real-time options valuation engine** implementing Monte Carlo simulations, Binomial Trees, Black-Scholes, Heston stochastic volatility, SABR, and Jump Diffusion models, powered by a data pipeline processing 5+ years of market data
- Developed an **interactive UI** to visualize option prices and compute **first- and second-order Greeks**, enabling detailed risk and sensitivity analysis
- Optimized **C++ algorithms** to deliver **10–100x faster** calculations suitable for near real-time trading insights; caching reduces storage API calls by **90%**

---

## Technical Skills

- **Languages:** Python, Java, JavaScript, TypeScript, C++, C, HTML/CSS, R, Bash
- **Frameworks & Libraries:** React, Next.js, React Native, Expo, Plotly Dash, MLKit
- **Cloud & APIs:** Firebase (Auth, Firestore, Cloud Messaging, Cloud Functions), Oracle Cloud, Yahoo Finance API, Telegram Bot API, App Store & Google Play
- **Embedded:** STM32, Embedded C, SPI, I2C, W5500 Ethernet
- **Developer Tools:** Git, GitHub, VS Code, CMake, npm, pip, Figma
- **Methods:** Monte Carlo Simulations, Options Pricing Models, Test-Driven Development, Monorepo Architecture

---

## Certifications

**AWS Certified AI Practitioner** (Sept. 2025) · **Bloomberg Market Concepts** (June 2025) · **Inspirit AI Scholars** (Aug. 2024)