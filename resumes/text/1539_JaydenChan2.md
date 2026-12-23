# Jayden Chan

[linkedin.com/in/jayden-d-chan](https://www.linkedin.com/in/jayden-d-chan/) | [github.com/JaydenChan2](https://github.com/JaydenChan2) | [jaydenchan.xyz](https://jaydenchan.xyz)

## Education

### University of Waterloo & Wilfrid Laurier University — Bachelor of Computer Science & Bachelor of Business Administration | Double Degree, With Co-op (May 2030)

Waterloo, Ontario

- **CS Coursework:** Object-Oriented Software Development*, Logic & Computation*, Elementary Algorithm Design & Data Abstraction, Designing Functional Programs
- **Math & Stats:** Probability*, Linear Algebra, Calculus, Algebra
- **Business Coursework:** Introduction to Financial Accounting*, Financial Management*, Organizational Behaviour*

## Technical Skills

- **Languages**: Python, TypeScript, JavaScript, Ruby, SQL, C/C++, Java, Bash, HTML/CSS
**Frontend**: React, Next.js (App Router), Vite, Tailwind CSS, React Router, Framer Motion, Web Audio API
**Backend**: Node.js, Express, Ruby on Rails, FastAPI, Flask, Gunicorn, Prisma, Pydantic, JWT/bcrypt auth
**APIs & Integrations**: Shopify GraphQL Admin API, Stripe API, Gemini API, ElevenLabs API, Chrome Extensions API, WHO GHO, CDC, NOAA GFS, Open-Meteo, Copernicus CDS
**ML & Data**: Pandas, NumPy, SciPy, scikit-learn, TensorFlow, OpenCV, MediaPipe, Librosa, basic-pitch, Demucs, faster-whisper, mir_eval, NetCDF
**Cloud, Databases & Tools**: PostgreSQL, SQLite, Supabase, Neon, Redis, Docker, Docker Compose, Git, GitHub Actions, Linux, Vercel, Render, Modal, AWS, MAVLink, Unity, MetaHuman
**Testing**: pytest, Minitest, Vitest, Supertest, Node.js test runner (node:test)
**AI Tools**: Claude Code, Codex
**Concepts**: REST API Design, ETL & Data Pipelines, Feature Engineering, Data Imputation, Backtesting & Lookahead-Bias Control, Caching, RAG, Computer Vision, Audio Signal Processing, Dynamic Programming (Viterbi), Concurrency & Multiprocessing, Serverless Deployment, Authentication & API Security, Accessibility (WCAG), Internationalization (i18n)

## Experience

### Software Engineer Intern — World Health Network (May 2026 – Present)

Remote

- *Stack: Python, Pandas, NumPy, REST APIs, NOAA GFS, Open-Meteo, Fortran (simulation consumer)*
- Build a Python **ETL pipeline** ingesting vaccination, outbreak, and variant data from **4 public health APIs** including WHO, CDC, and OWID, with incremental updates feeding a Fortran simulation of **15+ pathogen variants**.
- Engineer predictive features from meteorological and infrastructure-quality data in Pandas, improving a pathogen transmission forecasting model by **4% RMSE** over baseline.
- Design a tiered **data imputation** system using World Bank country classifications to fill missing vaccination series, tagging every imputed row with provenance metadata so downstream models can audit or exclude synthetic inputs.
- Integrate NOAA GFS and Open-Meteo weather APIs into the model's input pipeline, interpolating to **1km** resolution to replace **50km** grid approximations in transmission modeling.
- Normalize data from sources with different schemas, update cadences, and country coding into one consistent input format for the simulation, so new sources can be added without touching model code.

### Full-Stack Developer — GENIBOO (HRSPRO) (July 2026 – September 2026)

Remote

- *Stack: Next.js 16, React 19, TypeScript, Tailwind CSS v4, Stripe*
- Built and shipped the nonprofit's production site ([geniboo.ca](https://www.geniboo.ca)) in **Next.js 16** (App Router), React 19, TypeScript, and Tailwind v4, giving families one place to register for **9 program categories**.
- Integrated **Stripe** into payment and registration flows covering program fees, financial-assistance applications, and donations, keeping card data on Stripe and confirming payments server-side via signed webhooks.
- Wrote a lightweight **i18n** layer and light/dark theme system with **no external dependencies**, switching the full site between English and French in place on the same URL.
- Gathered requirements directly from the organization's Executive Director through regular check-ins, translating program needs into scoped feature specifications prioritized against a fixed project brief.

### Autonomy Engineer — Waterloo Aerial Robotics Group (WARG) (March 2026 – Present)

Waterloo, Ontario

- *Stack: Python, multiprocessing, MAVLink, OpenCV*
- Design a concurrent worker system spanning **3 parallel processes** using Python's multiprocessing library, reducing command execution latency by **40%** relative to the prior sequential implementation.
- Process real-time drone telemetry at **50 Hz** via MAVLink, driving a closed-loop control system that delivers altitude and yaw corrections within **200ms** per command cycle.
- Implement a **30fps** object detection system in OpenCV using HSV colorspace filtering, tracking targets across **5+ lighting conditions** in outdoor field tests.

### Software Developer Intern — FuturIQ Inc. (July 2024 – October 2024)

Brampton, Ontario

- *Stack: Unity, MetaHuman, Python, JavaScript*
- Built an interactive 3D digital human with **Unity** and **MetaHuman**, integrating it into the company's web app through an API; internal testing showed **~25% longer** user sessions.
- Built a Python chatbot backend that generated content recommendations, saving an estimated **3 hours a week** of manual review.
- Built the web interface connecting users to the digital human and chatbot, wiring the frontend to the Python backend.

## Projects

### [Spike or Stay](https://github.com/JaydenChan2/Shopify-Trend-Analyzer) | [Live](https://spike-or-stay-ecsk.onrender.com/) | Ruby on Rails 8, Python, scikit-learn, Shopify GraphQL Admin API, Wikipedia Pageviews API, Wikidata SPARQL, Docker, Render, GitHub Actions (2026)

- Built a **Shopify app** in Rails that labels a store's products as riding a lasting trend or a short-lived spike from Wikipedia pageview data, with a confidence score and per-feature reasons for each label.
- Designed a **pre-registered backtest** on **32** candidate trends; logistic regression hit **75%** leave-one-out accuracy (95% CI 51–90%, n = 16) vs **62.5%** for a "still rising" baseline, with tests that inject fake future data to rule out **lookahead bias**.
- Added a **hindsight check** that scores replayed predictions against the following year using the backtest's own label rule, ported to **Ruby** and parity-tested against Python to **1e-9**, flagging in-sample trends so they aren't shown as accuracy.
- Built **Discover**, which ranks the top 5 rising products without a store by pooling 4 weeks of Wikipedia's most-read lists (~**2,400 articles**), filtering to products via Wikidata's type graph, and ranking by momentum, then running each through the same model checks.
- Cut a cold Discover scan from **60–100s** to **~6s** by replacing fragile SPARQL path queries with a level-by-level graph walk, shipping a **6,800-type** snapshot, and running API calls in parallel batches within Wikidata's concurrency limits.
- Integrated the **Shopify GraphQL Admin API** via client-credentials tokens refreshed before expiry, with a public demo mode that keeps each visitor's mapping fixes in their own session, layered over shared defaults.
- Cut warm dashboard load from **1.2–1.6s** to **0.2–0.3s** (5×) on Render's free tier with layered caching keyed on product and override fingerprints, a ~15ms page shell, cache warming on boot, and a GitHub Actions keep-alive.
- Hardened the public deploy with a nonce-based **Content-Security-Policy**, per-IP rate limiting, and input validation, backed by **193 automated tests** and a dependency-free headless Chrome check for layout overflow and console errors.

### [Music to Sheet Converter](https://github.com/JaydenChan2/Music-to-Sheet-Converter) | [Live](https://music-to-sheet-converter.vercel.app/) | React, Vite, Tailwind CSS, Flask, basic-pitch, Demucs, Librosa, yt-dlp, ffmpeg, Web Audio API, Modal, Vercel (2026)

- Built a full-stack app that turns guitar recordings (MP3, WAV, FLAC, MP4 and more, or a YouTube/SoundCloud/Bandcamp link via **yt-dlp**) into playable tabs in 4/4 bars, with a React 19 + Vite + Tailwind frontend and a Flask API.
- Deployed the React frontend on **Vercel** and the Flask ML backend as a **serverless** CPU function on **Modal** that scales to zero when idle, keeping hosting costs to cents.
- Chained a multi-stage audio pipeline: ffmpeg decoding, **Demucs** (htdemucs_6s) source separation to isolate guitar from vocals, drums, and bass, Spotify's **basic-pitch** for polyphonic note detection, and Librosa beat tracking to quantize notes onto a 16th-note grid.
- Implemented a **Viterbi** search over candidate string/fret positions that minimizes hand movement and finger stretch, turning raw pitches into fingerings a guitarist can actually play.
- Added **slide detection** by analyzing basic-pitch's pitch contours, separating slides (which sweep through the frets in between) from re-picks and hammer-ons (which jump), and notating them in the tab.
- Benchmarked the pipeline on **GuitarSet** (60 held-out clips, **11,280 notes**) with mir_eval, reaching **71.3%** note-onset F1 and **55.2%** exact string-and-fret accuracy, tuning the only free parameter on a separate 20-clip validation split.
- Quantified the accuracy cost of readable output: raw basic-pitch notes score **79.2%** onset F1, so snapping to a 16th-note tab costs about **8 points**, a tradeoff made deliberately for playability.
- Profiled the pipeline on a full-band 3-minute song, transcribing it in **6.2s** (29× faster than real time) and **17.5s** with Demucs guitar isolation; on CPU, source separation took ~**90%** of runtime (63 of 70s), so isolation became a toggle users can skip for solo recordings.
- Built an in-browser guitar synth using **Karplus-Strong** plucked-string synthesis on the Web Audio API with **4 tones** (acoustic, nylon, clean, overdriven), 50–75% slow-down, bar looping, a metronome, live bar highlighting with click-to-seek, and MIDI/TXT export.
- Supported **10 preset tunings** (Drop D, Open G, DADGAD, etc.) plus custom tunings and capo positions, writing frets relative to the capo and remembering the player's setup between sessions.
- Wrote a reproducible GuitarSet benchmark script plus a fast smoke test using a real recording and synthetic clips (including slides) for quick regression checks during development.

### [Job Application Tracker](https://github.com/JaydenChan2/Job-Application-Tracker) | [Live](https://job-application-tracker-nine-jade.vercel.app/) | Next.js, React, TypeScript, Node.js, Express, PostgreSQL, Prisma, Tailwind CSS, Chrome Extensions API (July 2026 – Present)

- Built a full-stack job search platform with a **Next.js 16** / React 19 frontend, an Express + TypeScript REST API, and a PostgreSQL database modeled in Prisma across **7 related models**.
- Implemented stateless **JWT authentication** with bcrypt password hashing and per-user data isolation across every API route.
- Deployed the frontend, API, and database separately to Vercel, Render, and Supabase, with Prisma migrations running automatically on each deploy and **Docker Compose** for local development.
- Hardened the API with input validation, origin-restricted CORS, request body-size limits, and centralized async error handling.
- Built a job **recommendation engine** that pulls recent postings from **~80 companies** through public Greenhouse, Lever, and Ashby APIs instead of scraping, and ranks them against the user's resume.
- Filtered recommendations by match threshold, posting date, location or remote, and estimated seniority fit, merging the same role posted in multiple locations and excluding jobs already tracked or dismissed.
- Designed a shared **stale-while-revalidate** in-memory cache that scans **~1,900 postings** in ~**20s** cold and returns results in **under 50ms** warm, refreshing in the background.
- Resolved third-party rate limiting (**HTTP 429**) by capping each job board at **2 requests per refresh** and reusing unchanged postings between refreshes.
- Built an ATS-style keyword matcher on a **143-skill taxonomy** with aliases, implication rules (PostgreSQL implies SQL), and weighting by mention frequency, showing users which skills matched and which are missing.
- Reduced false matches with minimum-evidence thresholds and by ignoring the hiring company's own name as a skill (e.g., "GitLab" being read as Git).
- Developed an interview-chance predictor using **Bayesian (MAP) logistic regression** over resume match, missing key skills, experience gap, role seniority, referrals, and time without a response.
- Set the model's priors from typical hiring-funnel rates and refit it to each user's own outcomes, reporting a likely range from the **posterior covariance** and the main factors behind each estimate.
- Built resume upload with text extraction from PDF, DOCX, and TXT (pdf.js, Mammoth), using **SHA-256** hashing of the extracted text to catch the same resume uploaded in different formats.
- Wrote a heuristic parser that estimates years of experience from date ranges and detects current-student status to feed seniority matching.
- Built a **Chrome extension** that auto-saves an application when a "submitted" confirmation appears on **8 job platforms**, including LinkedIn, Indeed, Workday, and Greenhouse.
- Extracted job details from structured page data first, falling back to site-specific selectors, with duplicate-save prevention and an undo option.
- Built an application pipeline tracking **7 statuses** with automatic status-change history (logging every transition instead of overwriting), contacts, notes, deadlines, follow-up reminders, and a "needs attention" panel.
- Added pipeline analytics (response, interview, and offer rates), search, filtering, sorting, and CSV export.
- Wrote **167** unit and HTTP-level integration tests (Vitest, Supertest) that run in ~1.1s with no database or network, reaching **97%** statement and **87%** branch coverage.
- Verified the suite by injecting **5 deliberate bugs** (password check, status history, filters, dismissals, skill thresholds), all caught; the tests also surfaced **3 real bugs**, including graduates misread as current students, which understated years of experience.
- Ran type checks, tests, and the skill-quality check in **GitHub Actions** on every push.

### [Lynx | Hack Canada 2026](https://github.com/JaydenChan2/Lynx) | Python, FastAPI, RAG, Google Gemini, ElevenLabs, React (March 2026)

- Designed and implemented a **RAG** pipeline in FastAPI that parsed **50+ pages** of technical IP documentation into a structured knowledge graph, cutting manual analysis time from several hours to **under 2 minutes**.
- Built a REST API layer connecting document ingestion to an investor-matching engine, achieving **85% mandate-alignment accuracy** across **40+ investor profiles**.
- Made the pitch simulator **async end to end**, running Gemini persona generation and ElevenLabs voice synthesis concurrently to keep each turn under **800ms**.
- Integrated Google Gemini for AI-generated investor personas and ElevenLabs for synthetic voice output, powering a real-time adversarial pitch simulator.

### [Facet](https://github.com/JaydenChan2/chud-ai) | [Live](https://chudjs.vercel.app/) | Python, Flask, MediaPipe, OpenCV, NumPy (2025)

- Built a real-time computer vision service in Python/Flask that tracks **468 facial landmarks** per frame with MediaPipe and OpenCV at under **50ms per frame** (24fps) from a standard webcam.
- Wrote a NumPy geometry engine that converts landmark coordinates into **5 facial proportion metrics**, streamed live to a browser dashboard.
- Averaged each metric over a **10-second** scan window instead of scoring single frames, trading instant feedback for results that stay consistent across runs despite head-pose and lighting noise.

### [Personal Website & Activity Tracker](https://github.com/JaydenChan2/Personal-Website) | [Live](https://jaydenchan.xyz) | Next.js, TypeScript, Tailwind CSS, Supabase, Vercel (2026)

- Modeled activity logging as a stream of **switch events** (each log starts a new activity and ends the previous one), deriving session durations from the gaps between entries so logging from the iOS Shortcut takes a single tap.
- Built server-rendered **SVG charts** with CSS-only hover and a shared scale across categories, each paired with a screen-reader table of the same data, so the activity page needs no charting library or client JavaScript.
- Kept all site content (projects, experience, bio) in TypeScript files separate from UI code, with a todo() helper that renders missing info as a red placeholder so unfinished content can't ship unnoticed.
- Wrote a **local Supabase mock server** with optional seeded data, letting the full tracker flow (Shortcut POST to /activity page) be tested end to end without a real database.
- Accessed Supabase from a server-only module using plain fetch instead of the SDK, keeping the service-role key out of the client bundle, and cached the public summary for **15 minutes** to limit database reads.

## Leadership

### Founder, President & Instructor — AI and Game Development Club, Dufferin-Peel Catholic DSB (September 2024 – June 2025)

Brampton, Ontario

- Founded the club and grew it to **40+ active members**, building the full curriculum from scratch and teaching weekly.
- Taught CNNs and RNNs in **TensorFlow** across **8+ hands-on workshops**.
- Led teams to **4th and 5th place** at the 2025 Dufferin-Peel board-wide competition, the school's best result to date.
