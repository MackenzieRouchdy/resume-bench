# Devah Schaefers

## Education

**University of California, Berkeley** | **Expected Graduation: May 2027**

*Bachelor of Arts in Computer Science & Data Science* | **GPA: 3.97**

## Experience

### NeuroTech @ Berkeley — Machine Learning Engineer (Janurary 2026 – Present)

Berkeley, CA

[Python, Pytorch]

- Achieved **5° RMSE** on a **supervised regression** task predicting **gait angle** from **16-channel EEG** data using **PyTorch**, enabling **BCI-driven exoskeleton control** for **spinal cord injury** rehabilitation
- Designed a **CNN-LSTM architecture** where a CNN extracts spatial-spectral features using **pooling layers** for temporal downsampling, feeding compressed sequences into an **LSTM** for gait angle regression
- Preprocessed raw EEG data with **artifact removal**, **bandpass filtering**, and **per-channel normalization**, then constructed **overlapping sliding windows** to generate temporally aligned training samples

### Synopsys (Contract) — Data Scientist (August 2025 – December 2025)

Berkeley, CA

[Python, Pytorch, TorchGeometric]

- Trained and compared **linear regression**, **random forest**, **gradient boosting**, and **GNN** models to predict chip power consumption from circuit features, evaluating on **MAE**, **RMSE**, and **MAPE** across 50–100 designs.
- Built a GNN using **PyTorch Geometric** with graph attention layers on netlist graphs, benchmarking against tabular baselines on accuracy and inference speed, with **SHAP** analysis to identify dominant features.

### Open Project — Vice President of Projects (January 2025 – December 2025)

Berkeley, CA

[Next.js, SQL]

- Led **15+ developers** across **10+ teams** in UC Berkeley's **largest CS club** (**150+ members**); guided technical direction and mentored on data modeling, schema design, and query optimization.
- Designed **PostgreSQL schemas** for member, project, and application data with **Drizzle ORM**, defining tables, relationships, and indexes for **10+ teams**; built an internal **Next.js/Supabase** system for **200+ applications/semester**.
- Built an **LLM-powered RAG system** for chess coaching that extracted tactical and strategic features from board states, retrieved similar historical positions and concept templates, and improved agent performance by **20%** on an evaluation set.

*Data Engineer* (Python) | August 2024 – January 2025

- Built an **async web scraper** in **Python** with **Playwright**, issuing **10,000+ HTTP requests** per run and reducing collection time by **100×**; transformed schedule data for **600+ classrooms** into a structured **JSON** availability model with **Pandas**, powering a student-facing tool querying **100K+ records**.
- Built a **Python data pipeline** cleaning and normalizing **500K+ ingredient entries** with **spaCy** and regex, loading standardized data into a **normalized SQLite schema** via batch **Pandas** scripts; added indexes and query profiling to keep lookups under **20 ms**.

## Projects

**Disaster Response NLP** (Python)

- Analyzed **~45K disaster tweets** across **14 events** using **RoBERTa**, **VADER**, and geospatial text features to identify **high-need wildfire locations**, implementing **batch processing** to cut inference time **by half** while extracting actionable signals from social media data for disaster response.

**Structured Document Editing Agent** (TypeScript, AI SDK)

- Built an **LLM-powered agent** for structured document editing via tool calls, using an intermediate representation to ensure safe, consistent transformations across multi-step edits and **reducing manual editing time by 60%**.

## Skills

**Languages:** Python, SQL (PostgreSQL, SQLite), Rust, C, TypeScript

**Data Tooling:** Modeling, normalization, ETL/ELT, scraping, batch/async processing, Pandas, NumPy, spaCy

**Tools & Platforms:** PostgreSQL, SQLite, Supabase, Drizzle, Flask, Playwright, BeautifulSoup, Git/GitHub, CI/CD
