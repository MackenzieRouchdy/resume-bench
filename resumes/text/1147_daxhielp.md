# daxhielp

Daxhiel Perugorria Ruciel https://daxhielp.github.io | daxhielp.github.io https://linkedin.com/in/daxhielp | linkedin.com/in/daxhielp https://github.com/daxhielp | github.com/daxhielp

## Education

### University of Texas at Austin — Bachelor of Science in Computer Science (2025 – Expected May 2029)

Austin, TX

- **Relevant Coursework:** Data Structures and Algorithms, Probability and Statistics, Linear Algebra, Computer Systems, Computer Organization and Architecture, Discrete Mathematics

## Technical Skills

- **Languages:** Python, SQL, Java, C/C++, JavaScript, Rust
- **Data:** data pipelines, deduplication, data validation, Microsoft Access, Excel, Tableau, Data Visualization, scikit-learn, LightGBM, XGBoost
- **Software:** pytest, Pydantic, FastAPI, Supabase, Linux, GitHub

## Experience

### Project Advance Austin — Project Management & Data Analytics (Aug 2026 – Present)

- Migrating a nonprofit's fragmented Microsoft Access/Excel program records into a consolidated database, deduplicating and normalizing records to support repeatable yearly updates (5-student team).
- Building a Tableau geospatial map of 2025 program data (children by county and state, mothers by prison facility, mother–child distance) to support donor fundraising.

### Getfertilizerwiser — Freelance Web Developer (Feb 2026 – May 2026)

Austin, TX

- Structured client content into typed static data models (team bios, events, sponsors, resources), integrated Formspree and Cloudinary for form handling and media delivery, and deployed to production on Vercel.

### Code2College — Course Instructor (Jun 2026 – Jul 2026)

Remote

- Instructed 24+ students over an 18-session curriculum, with 95% average attendance and 97% average quiz score.
- Taught Python programming, object-oriented design, error handling, and basic data management.

## Projects

### Datahack 2026 | Skip-Prediction Machine Learning Model (Python, LightGBM, scikit-learn) (Mar 2026)

- Team of 4 in UT Austin's MLDS data science club machine learning hackathon; one of 5 finalists, ranked first among them on the organizers' performance score.
- Co-designed the data pipeline and session tokenization; explored the data and ran baseline models (XGBoost, then an LSTM); built most of the presentation.
- Tokenized each listening session into user-attribute tokens, track tokens from clustered audio features, and skip-history and position context tokens to predict the next skip.
- Team's causal Transformer + LightGBM weighted ensemble reached 86.50% validation accuracy vs. an 83.77% starter baseline (26,899-sample split).

### qumixer-py | Python Library for Allen & Heath Qu-series Mixers (Sep 2026)

- Implemented the vendor's MIDI-over-TCP protocol from its published reference, then corrected parameters against the physical mixer where the reference was off.
- Exposed matching synchronous and asynchronous APIs (QuMixer/AsyncQuMixer) over a tiered parameter registry, plus probe, monitor and record/replay command-line tools.
- Built a fake console emulator with golden-vector fixtures so the encode/decode path is tested without the hardware.

### VibeDungeon | AI Agent-Driven Game (Python, Pydantic, OpenAI SDK, pytest) (May 2026 – Jun 2026)

- Solo-designed every system (game engine, agent architecture, tool and validation layer) of a Python dungeon crawler whose large language model (LLM) agent layer is isolated from the core game logic; implementation mostly written with AI tools.
- Validated tool-call arguments against numeric ranges and enum allowlists, returning rejected calls as errors so the model self-corrects; capped tool loops at 5 turns (8 for NPCs) and added Pydantic output validation with a retry and fixed fallback.
