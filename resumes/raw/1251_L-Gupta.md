<!--
  MASTER RESUME — add every project/experience here, no matter how many.
  The Resume Agent will SCORE each project against the job description
  and automatically pick the top 3 most relevant ones per application.

  Format rules:
    # Name                    ← one H1 at the top
    ## Section                ← Education / Experience / Open Source / Projects / Technical Skills
    ### Entry Title           ← one H3 per role, project, or contribution
    **Date or bold info**     ← dates, degree, etc.
    - bullet                  ← accomplishments

  Education, Experience, and Technical Skills are ALWAYS included.
  Open Source and Projects are scored and filtered per JD.
-->

# Lakshya Gupta

[email redacted] | [phone redacted] | github.com/L-Gupta | lakshyagupta.vercel.app

## Education

### University of Wisconsin–Madison
**B.S. Computer Science, Data Science & Mathematics — May 2028**

Relevant Coursework: Data Structures, Backend & Systems Programming, Database Systems, Operating Systems, Linear Algebra, Probability & Statistics

## Experience

### CTO & Co-Founder | TAM
**Oct 2025 – Present**

- Architected a microservices backend using FastAPI, Celery, Redis, and PostgreSQL to automate financial document processing at scale.
- Led a team of three engineers to build async processing pipelines with retry logic, rate limiting, and structured error handling, cutting document review time by ~35% versus manual baselines.
- Integrated Tesseract OCR, OpenAI GPT, and spaCy into production pipelines with fallback strategies and request batching to extract structured data from 100+ page due-diligence packages.

### AI Intern | Webuters Technology
**Apr 2025 – Aug 2025**

- Engineered a full-stack mock interview platform (React + FastAPI) with real-time audio/video capture via WebRTC and asynchronous analysis across multiple services.
- Designed a REST API layer integrating four third-party services (Deepgram, facial recognition, LLM validation, vector search), handling concurrent requests, quota limits, and error propagation.
- Implemented automated PDF report generation with ReportLab, using batched processing and streaming responses to cut memory usage on large reports.

### Research Assistant | Prof. Manolis Vlatakis, UW–Madison
**May 2026 – Present**

- Studied computational complexity of finding first- and second-order stationary points (FOSPs/SOSPs) in non-convex optimization, the core convergence target of modern neural network training.
- Constructed reductions between unconstrained optimization problems and complexity classes (PLS, CLS, TFNP) to establish PLS-completeness results and rigorous hardness guarantees for local-search-based optimization.
- Analyzed query complexity to characterize how much information an algorithm must gather to guarantee convergence to an approximate stationary point.

## Open Source

### Contributor | NoUI (adopt.ai)
**Apr 2026 – Present**

- Hardened the workflow compiler's HAR-ingestion path by introducing `HarValidationError` to reject empty, malformed, or no-API captures before code generation, preventing silent generation of zero-tool MCP servers and Skills.
- Re-mapped the export endpoint's failure modes to return `422 Unprocessable Entity` with a descriptive message on invalid input, reserving `500` for genuine bugs, and confirmed no output artifacts are written on failed validation.

## Projects

### EarningsLens — 1st Place, CursorHacks
**Apr 2026**

- Built a full-stack platform that detects deception in live earnings calls, scoring executive transcript segments across 11 linguistic signal types (hedging, deflection, overclaiming) using Claude AI with forced tool use.
- Engineered a FastAPI backend with ChromaDB vector search and sentence-transformers embeddings, paired with a React/TypeScript frontend proxying live Finnhub market data alongside real-time deception scores.
- Designed contradiction detection that semantically matches executive claims against indexed SEC filings (10-K, 10-Q), surfacing conflicts between live statements and prior disclosures.

### AuraHealth — Google Award Winner, CheeseHacks
**Mar 2026**

- Built a full-stack AI nurse agent that calls patients post-consultation, runs structured health check-ins via real-time voice conversation, and escalates high-urgency cases to doctors via SMS.
- Engineered a FastAPI backend orchestrating Twilio WebSocket audio streaming, Google Cloud STT/TTS, and Vertex AI Gemini for real-time bidirectional voice AI, backed by a Next.js doctor dashboard and PostgreSQL call logging.
- Implemented a RAG pipeline using Pinecone and `text-embedding-004` to ground every conversation in the patient's specific consultation PDF for medically contextual responses.

## Technical Skills

**Languages:** Python, Java, JavaScript, SQL

**Backend & Systems:** FastAPI, REST APIs, Async/Await, Microservices, WebSockets

**Frontend:** React.js, Next.js, TypeScript, HTML/CSS

**Databases & Infrastructure:** PostgreSQL, MySQL, Redis, Docker, Celery, SQLAlchemy, Pinecone, Git/GitHub
