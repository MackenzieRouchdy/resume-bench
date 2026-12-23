# Bat-Orgil Erdenebat

[github.com/BatOrgil7](https://github.com/BatOrgil7) | [linkedin.com/in/bat-orgil-erdenebat](https://linkedin.com/in/bat-orgil-erdenebat) | Memphis, TN

## Education

### University of Mississippi — Bachelor of Science in Computer Science – Data Science Emphasis; Math Minor, GPA: 3.78 (Expected May 2027)

Oxford, MS

- **Relevant Coursework:** Algorithms & Data Structure Analysis, Combinatorics, Linear Algebra, Statistics, Machine Learning, Database Systems, Information Visualization, Operating Systems, Computer Organization
**Awards:** Freeman Grant - $9,000, Chancellor's Honor Roll Fall 2024, Spring 2025
**Certifications:** Machine Learning Foundations e-Certificate (Cornell University) Break Through Tech August 2026; Career Essentials in Generative AI (Microsoft, LinkedIn) June 2024

## Technical Skills

- **Languages:** Python, R, Java, SQL, C++, Rust, JavaScript, TypeScript, C, LaTeX, Assembly
**Libraries/Frameworks:** PyTorch/Keras, TensorFlow, Hugging Face Transformers, Scikit-learn, OpenCV, Pandas, NumPy, MediaPipe, Flask, Tailwind CSS, Matplotlib, Seaborn, Streamlit
**Tools/Platforms:** Linux, Git, GitHub, Neo4j, Google Cloud, MongoDB, MySQL, Docker, SQLite, GitLab, AWS

## Professional Experience

### Accenture — AI Studio Fellow (August 2026 – Present)

New York, NY

- Building an end-to-end contract review pipeline on the CUAD corpus (510 commercial contracts, 13.8K annotated spans, 41 clause categories), designing a chunking strategy for variable-length legal text and establishing a TF-IDF baseline scored on per-category precision/recall/F1 to counter severe class imbalance.
- Fine-tuning a transformer encoder for multi-label clause classification paired with an explainable rule-based risk-scoring layer, rolling clause-level Low/Medium/High flags into a contract-level triage score that lets legal reviewers prioritize which contracts to open first.

### PotatoNet Co., Ltd. — Machine Learning Engineering Intern (June 2026 - Present)

Seoul, South Korea

- Designed and populated a 6.5M-node Neo4j graph linking URLs through shared infrastructure (TLS certificates, IPs, nameservers, registrants, ASNs), with idempotent, resumable, rollback-tagged ingestion ETL automated as daily cron pipelines to keep the graph and its risk labels in sync with source data.
- Engineered multi-degree evidence metrics per URL (infrastructure rarity, peer-bad-share with explicit denominators, hop distance, independent-path counts) exposed through a read-only evidence API, enabling an unseen URL to be triaged in real time from its infrastructure neighborhood and surfacing 202,870 new investigation leads from 1.01M flagged URL IDs.
- Trained a calibrated LightGBM classifier over graph and time-based features (domain age, certificate lifetime, infrastructure rarity) under leakage-aware, group-wise evaluation with a train-only labeling guard, applying it to surface mislabeled false positives rather than merely reproduce existing automated labels.

## Projects

### Census Income Classification | [github.com/BatOrgil7/census-income-ml-pipeline](https://github.com/BatOrgil7/census-income-ml-pipeline)

- Built an end-to-end ML pipeline on the U.S. Census Income dataset (32K+ records) to predict annual income. EDA, median imputation, log-transform of skewed features, one-hot encoding, and leakage-free scaling used. Tuned logistic regression via GridSearchCV, scoring on F1 to address class imbalance rather than misleading accuracy.
- Implemented a 3-layer Keras neural network for the same task and found it only matched logistic regression on F1 (0.70 vs 0.68), concluding the simpler, interpretable model was preferable for this tabular problem.
- Audited model coefficients for fairness and surfaced a discrimination risk, informing a recommendation against naive deployment for lending use.

### Multi-Modal RAG Chatbot | [github.com/BatOrgil7/signstream-eval](https://github.com/BatOrgil7/signstream-eval)

- Built a persistent long-term memory system for a Gemini-powered conversational agent, using a secondary lightweight model as a memory-extraction agent that emits schema-enforced JSON add/update/delete operations over SQLite, classifying entries as semantic, procedural, or episodic and resolving contradictions by updating records in place rather than accumulating duplicates.
- Implemented retrieval-augmented generation over a document store and the memory layer without a vector database, ranking candidates by cosine similarity on Gemini embeddings to inject top-ranked context per turn.

- Added multimodal image and document input to the Streamlit interface, with token-streamed responses, rolling summarization to bound context growth, and Docker packaging.
