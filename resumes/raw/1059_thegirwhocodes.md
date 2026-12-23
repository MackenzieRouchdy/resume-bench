# NAOMI IVIE
**Middletown, CT** · **[phone redacted]** · **[email redacted]**  
[GitHub: thegirwhocodes](https://github.com/thegirwhocodes) · [LinkedIn: linkedin.com/in/naomi-ivie](https://linkedin.com/in/naomi-ivie) · [Portfolio: naomiivie.vercel.app](https://naomiivie.vercel.app)

---

## EDUCATION

**WESLEYAN UNIVERSITY** — Middletown, CT  
*Bachelor of Arts in Computer Science & Economics* · **Cumulative GPA: 3.7 / 4.0**  
*Expected May 2027*  
* **Honors & Awards:** Inaugural Wesleyan African Scholar ($360,000 four-year merit scholarship awarded for academic distinction and leadership); 1st Place Wesleyan New Venture Awards ($9,200); 2nd Place MIT Sloan Africa Business Challenge ($3,000); Oxford University Map the System Runner-Up.  
* **Relevant Coursework:** Algorithms & Data Structures (Comp 211), Applied Data Analysis, Econometrics, Discrete Mathematics, Probability Theory, Corporate Finance.

**DARTMOUTH COLLEGE, TUCK SCHOOL OF BUSINESS** — Hanover, NH  
*Tuck Business Bridge Program (Finance, Accounting, Strategy)* · *Jan. 2026*  
* Defended discounted cash flow (DCF) valuation of Coca-Cola ($250B+ market cap) to Goldman Sachs Managing Director and Bain Capital Partner.

**AFRICAN LEADERSHIP ACADEMY (ALA)** — Johannesburg, South Africa  
*High School Valedictorian* · *Sept. 2021 – June 2023*  
* Graduated top of class (5% acceptance rate Pan-African institution); 10/10 A*s in Cambridge IGCSEs; Highest National Mark in Theatre (97%).

---

## TECHNICAL SKILLS

* **Languages:** Python, TypeScript, JavaScript, Swift, Java, SQL, C/C++, HTML/CSS, R.
* **AI & Agentic Systems:** LangGraph, LangChain, OpenAI Realtime API, Google Gemini Live / Flash, PyTorch, LoRA / QLoRA Fine-Tuning, Hugging Face Transformers, Whisper STT, ElevenLabs TTS, MediaPipe.
* **Backend & Systems:** FastAPI, WebSockets, Node.js / Express, Asterisk PBX, SIP Trunking, G.711 Audio Codecs, Docker, PostgreSQL, Supabase, SQLite, Redis.
* **Cloud & DevOps:** Linux (Ubuntu), Vultr Cloud, RunPod Serverless GPU, Cloudflare Tunnels, AWS S3, Vercel, Git / GitHub, Sentry.
* **Mobile & Frontend:** Next.js (React), React Native, SwiftUI, Tailwind CSS.

---

## TECHNICAL EXPERIENCE

**EDUCATION FOR EQUALITY / SABI** — Lagos, Nigeria & Middletown, CT  
*Founder & Technical Lead* · *Feb. 2026 – Present*  
* Bootstrapped an autonomous voice AI tutor serving foundational literacy and numeracy to 33M+ under-educated children across Nigeria over standard 2G telephony (`[phone redacted]`) at ~$0.41/student marginal cost.  
* Engineered full-duplex telephony voice pipeline streaming bidirectional 8 kHz G.711 mu-law audio via Africa's Talking SIP trunking into an Asterisk PBX and FastAPI WebSocket orchestrator connected to OpenAI Realtime (`gpt-realtime-2.1`) and ElevenLabs TTS.  
* Fine-tuned Whisper STT with LoRA on RunPod GPUs (`thegirwhocodes/sabi-stt`) against AfriSpeech and Common Voice corpora, incorporating telephone-codec compression and ambient street noise augmentation to accurately transcribe accented Nigerian English.  
* Deployed containerized microservices on dedicated Ubuntu nodes in Johannesburg (Vultr) to minimize intercontinental telephony round-trip latency to sub-800ms across West African cellular networks.  
* Selected for the UNICEF AI Ventures Accelerator ($10,000 equity-free award) and partnered with researchers for an active 500-student school evaluation.

**BFL & PACIFIC LAKE PARTNERS** — Boston, MA  
*AI Systems Intern & Fellow* · *Jan. 2026 – June 2026*  
* Architected end-to-end deal sourcing automation pipelines in Python using Claude and asynchronous workers, eliminating 6–8 hours/week of manual partner triage.  
* Designed an LLM-based multi-variable qualification workflow that scored and ranked 1,500+ acquisition targets against strict financial and geographic criteria ($2M–$10M revenue, $1M–$3M EBITDA, owner succession risk).  
* Automated programmatic data ingestion and entity resolution across Apollo API and state corporate registry filings, collapsing target research time from 10 hours to 1 hour per 500-company batch.

---

## SELECTED PROJECTS

**AYO / SAFELINE — Real-Time Child Crisis Telephony & Agentic Triage** · [GitHub](https://github.com/thegirwhocodes/safe-line)  
*Solo Creator · HackPrinceton Fall 2026 (LangChain, Healthcare & Sponsor Tracks)* · *Nov. 2026*  
* Developed a 24/7 emergency child-abuse reporting line utilizing Twilio Media Streams, WebSockets, and Gemini Live full-duplex audio with sub-second response latency.  
* Architected a deterministic 4-node **LangGraph** pipeline (`pii_scrubber` → dual-engine risk scorer → templated safety generator → automated dispatch) enforcing a rigorous regex safety floor alongside Gemini Flash evaluation.  
* Integrated voice biometrics using **ReDimNet2+** speaker recognition models over 8 kHz phone channels, enabling zero-credential caller re-identification across anonymous and burner numbers.  
* Built single-use zero-footprint web link dispatch over a Photon iMessage bridge, acquiring device GPS coordinates with ±13m accuracy and injecting real-time telemetry into active agent dialogue.

**DACTYL — Bidirectional ASL Translation Smart Glasses** · [Devpost](https://devpost.com/software/dactyl)  
*Co-Creator & Lead ML Engineer · 1st Place Overall Winner, Morgan Hacks 2026* · *Feb. 2026*  
* Built a real-time American Sign Language (ASL) bidirectional translation system converting video-captured signing into synthesised speech and spoken audio into AR captioning.  
* Implemented real-time skeletal tracking using MediaPipe landmark extraction feeding a hybrid Temporal Graph Convolutional Network (TGCN) and LSTM classifier to recognize continuous dynamic sign sequences.  
* Built a non-manual marker (NMM) facial expression detection pipeline and integrated Claude API context rewriting to resolve grammatical spatial ambiguity in ASL, delivering live speech in <1.2 seconds.

**ADJUTANT — Voice-First Offline Military Documentation Assistant**  
*Systems & Voice Pipeline Engineer · SCSP GenAI Hackathon (Team Charlie Mike)* · *April 2026*  
* Engineered a completely air-gapped, offline voice concierge enabling soldiers to execute complex bureaucratic tasks via conversational natural language on tactical hardware.  
* Built multi-turn voice-to-JSON extraction mapping spoken requests directly to standardized Department of the Army PDF forms (DA-31 Leave, DA-4856 Counseling, DD-1351-2 Travel with JTR per-diem math) with automatic regulatory citation validation in <15 seconds.

**GO / COMMITMENT ENGINE — Geofenced Accountability Mobile Application**  
*Lead iOS Developer* · *2026*  
* Developed native iOS application integrating Apple CoreLocation geofencing and Google Calendar API to compute dynamic transit ETAs.  
* Implemented automated financial penalty mechanism utilizing Stripe off-session payment intents triggered whenever physical destination geofences are breached past scheduled start times.

---

## AWARDS & LEADERSHIP

* **1st Place Overall**, Morgan Hacks 2026 (Dactyl ASL Translation Engine).  
* **1st Place Winner**, Wesleyan New Venture Awards 2026 ($9,200 capital grant).  
* **2nd Place Winner**, MIT Sloan Africa Business Challenge 2026 ($3,000 award; pitched Sabi AI tutor live to 100+ investors and judges).  
* **Fellow**, Patricelli Center for Social Entrepreneurship (Mentored by CNN executives and UN Ambassadors).  
* **Executive Board Member**, Wes_Code Club (Organized 8 campus hackathons and workshops, managing $2,000+ in travel stipends for 200+ engineering students).
