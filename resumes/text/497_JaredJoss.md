# Jared Joselowitz

London, United Kingdom | [jaredjoss123@gmail.com](mailto:jaredjoss123@gmail.com)

- **LinkedIn**: jaredjoselowitz
- **GitHub**: jaredjoss

## Summary

Lead AI Research Engineer owning the clinical safety-evaluation programme that gates every production release of LLM voice agents running across 200,000+ live patient calls. Research spans safety-focused evaluation, multi-agent simulation, LLM-as-judge methods, and ASR robustness. MSc in Applied Machine Learning (Distinction), Imperial College London; first author at COLM 2025 on LLM interpretability through inverse reinforcement learning, co-author at ACL 2025, EMNLP 2026, ML4H 2026 and IWSDS 2026.

## Experience

### Lead AI Research Engineer (promoted from Senior, Apr 2026) — Ufonia (2025-02 – present)

*London, United Kingdom*

- Own the clinical safety-evaluation programme that gates every production release of the LLM voice agents; set research direction for the science team and work directly with clinicians to build the validation evidence base behind release and regulatory decisions.
- Co-developed MATRIX, a multi-agent simulation framework for safety evaluation of clinical dialogue agents; its behaviour judge matched expert-clinician hazard detection (F1 0.96) in a blinded 240-dialogue assessment, across 2,100 simulated dialogues, 14 hazard scenarios, and 10 clinical domains.
- Built the ASR-safety evaluation behind WER is Unaware, a clinician-annotated benchmark and a GEPA-optimised LLM-as-judge reaching 90% accuracy and Cohen's kappa 0.816 against clinician safety assessments.
- Rebuilt prompt development around DSPy, replacing manual prompt engineering with automatic optimisation (GEPA optimiser) across both the clinical voice agents and the LLM judges to make prompts reproducible and auditable.
- Built the safety-evaluation pipelines behind these systems (reference-based, simulated-patient, and LLM-as-judge methods), spanning hazards from ASR errors to patient interruptions and multilingual interactions.

### Data Scientist — The Awareness Company (2022-09 – 2023-09)

*Johannesburg, South Africa*

- Worked in a cross-functional team on an AI-powered data-storytelling platform, investigating and improving the robustness of production ML models.
- Designed, trained, and deployed custom ML and computer-vision models (Azure Cognitive Services): a soil-moisture predictor, a poaching-risk model for Kafue National Park (Zambia), and an energy-demand forecaster.
- Used Azure OpenAI Service to fine-tune an LLM chatbot on company data, deployed to end users via an API.

### Junior Full-Stack Software Engineer — Tesserae (2022-02 – 2022-08)

*Johannesburg, South Africa*

- Worked in a five-person team on a full-stack AI annotation platform for business intelligence in the FinTech industry, across frontend (React) and backend (Django).
- Built end-to-end testing with Cypress and a WhatsApp annotation bot deployed on AWS Lambda.

## Publications

### From Text to Voice: How Real-Time Pipelines Change Interruption Recovery in Cascaded Clinical Agents ([openreview.net](https://openreview.net/forum?id=ez6dvTCMby))

### Does the Voice Matter? Evaluating Frustration Detection on Deployed Clinical Voice-Agent Calls ([arxiv.org](https://arxiv.org/abs/2611.21001))

### Same Eye, Different Scanner: A Decision-Reliability Benchmark for Frontier VLMs and OCT Foundation Models in Glaucoma ([openreview.net](https://openreview.net/forum?id=1I9Pfkv8dY))

### The Camera, the Split, and the Label: A Three-Check Audit of Glaucoma-Progression Prediction ([openreview.net](https://openreview.net/forum?id=AJbpzv4COc))

### When Patients Cut In: Extending Clinical Conversational AI Safety to Interruptions ([aclanthology.org](https://aclanthology.org/2026.findings-emnlp.2456/))

### When the Language Changes, Is It Still Safe? Multilingual Evaluation of Clinical Voice Agents ([openreview.net](https://openreview.net/forum?id=mfgdFCAplv))

### WER is Unaware: Assessing How ASR Errors Distort Clinical Understanding in Patient Facing Dialogue ([aclanthology.org](https://aclanthology.org/2026.iwsds-1.39/))

### Empathy as Interactional Accomplishment in Clinical Interactions with a Conversational Agent ([aclanthology.org](https://aclanthology.org/2026.healing-1.25/))

### Insights from the Inverse: Reconstructing LLM Training Goals Through Inverse Reinforcement Learning ([arxiv.org](https://arxiv.org/abs/2410.12491))

### ASTRID: An Automated and Scalable TRIaD for the Evaluation of RAG-based Clinical Question Answering Systems ([aclanthology.org](https://aclanthology.org/2025.findings-acl.857/))

### MATRIX: Multi-Agent simulaTion fRamework for safe Interactions and conteXtual clinical conversational evaluation ([arxiv.org](https://arxiv.org/abs/2508.19163))

## Talks

### Shipping AI to a Million Patients Without an A/B Test (June 2026)

*How Ufonia ships and keeps improving a regulated clinical voice agent without A/B testing on patients: simulate the highest-risk scenarios at scale, then improve it with reproducible, auditable prompt optimisation, using simulation as the release gate.*

Stage talk · AI Engineer World's Fair 2026 · San Francisco. [YouTube](https://youtu.be/McknwOzbmyg)

## Education

### Imperial College London — MSc (2023 – 2024)

*London, United Kingdom*

- Grade: Distinction.
- Relevant coursework: Machine Learning, Deep Learning (CNN, RNN, RL, autoencoders, VAE, GAN), Advanced Deep Learning Systems, Topics in Large Dimensional Data Processing, Computer Vision and Pattern Recognition, Optimization.
- Dissertation (Advisor: Dr. Sonali Parbhoo): a max-margin inverse RL method to recover the reward models of RLHF-tuned LLMs, reaching ~80% accuracy at recovering the ground-truth objective; models fine-tuned on the recovered reward showed lower toxicity than standard RLHF. Published at COLM 2025.

### University of the Witwatersrand — BSc (2018 – 2021)

*Johannesburg, South Africa*

- Grade: Distinction; ranked 1st in the final year.
- Final-year thesis (Advisor: Dr. Vered Aharonson): Quantifying the Effectiveness of Scientific Speeches on Climate Change, marked 97%. Led to four peer-reviewed publications.

## Technical Skills

- **Languages**: Python, JavaScript, C++
- **ML & LLMs**: DSPy, PyTorch, Hugging Face (Transformers, Datasets, TRL, PEFT), LangChain, scikit-learn, Pandas, NumPy
- **LLM providers & inference**: OpenAI, Anthropic, Google, Llama, OpenRouter, Ollama
- **Developer Tools**: Git, Docker, Weights & Biases, MLflow, SQL (PostgreSQL, MySQL, NoSQL), High Performance Computing
- **Cloud**: Google Cloud (Cloud Run, Vertex AI, BigQuery, Pub/Sub), AWS (Lambda, S3, SageMaker), Azure (AI Studio, Cognitive Services)

## Achievements

- Entelect Prize, ranked 1st in final-year cohort (2021); Isazi Consulting Prize, top 5 (2020)
