# Genova Mongalo

[linkedin.com/in/GMongalo](https://linkedin.com/in/GMongalo) | [gmango.dev](https://gmango.dev) | (178.2mm,8mm) https://ShankyShako.GitHub.io

## Education

### Georgia Institute of Technology — Master of Science in Computer Science, emphasis in Artificial Intelligence (Expected 2027)

Atlanta, GA

### University of Missouri-Kansas City (UMKC) — Bachelor of Science in Computer Science, summa cum laude (Aug. 2021 – Dec. 2024)

Kansas City, MO

## Experience

### Founding AI/ML Product Engineer — [Geometry NeuroScience](https://ghw.care) (September 2025 – Present)

Kansas City, MO

- Ported clinically validated mobility assessments from MATLAB prototypes to a production iOS app, within 0.56% of the clinical reference on a 15-biomarker postural-sway test and exact on 10-meter-walk gait speed.
- Built the on-device biomarker pipeline in Swift: 100 Hz CoreMotion capture, gravity removal, zero-phase Butterworth band-pass filtering, double integration, and PCA into 15 biomarkers with quality flags.
- Built an end-to-end clinical LLM assistant with patient-context retrieval and PubMed evidence via Entrez, self-hosted on Ollama (DeepSeek-V2 16B) and streaming over Flask REST + WebSocket in under 1 s.
- Led the product from MVP to production as founding engineer, owning the architecture and sprint cycles and keeping the clinical, engineering, and product sides in step.

### Federal AI/ML Engineer Contractor — Dayton, OH (May 2025 – August 2025)

AFRL Sensors Directorate Contracting Program, University of Dayton

- Built generative AI models that let a CNN classifier recognize real objects after training only on generated data, carried over by transfer learning, for AFRL/DoD.
- Devised a game-theoretic GAN training scheme, run on Slurm-parallelized compute; training on its output raised downstream classifier accuracy 50 percentage points over the baseline.

### AI/ML Engineer Research Intern — Kansas City, MO (June 2024 – Dec. 2024)

NSF REU AI-Empowered Cybersecurity - University of Missouri, Kansas City

- Built a transformer-based model that detects ransomware in Industrial Control Systems at 99% binary and 91% family classification accuracy; presented it at IEEE Big Data 2024 as solo author, now accepted for publication.

## Projects

### [LegacyScribe](https://gmango.dev/LegacyScribe) | Swift, SwiftUI, MLX, Speech Recognition, LLMs

- Built an on-device macOS dictation app I use daily (a SwiftUI fork of Hex) with swappable speech engines: 5.3% word error rate on Cohere Transcribe/MLX vs 8.8% on Parakeet, 10 s of audio in about 0.33 s.

### [CheckpointKC](https://www.checkpointkc.com) | React, Leaflet, Node.js, Express

- Built and deployed a live map of food, shelter, clothing, and medical resources from local organizations like Care Beyond, searchable by address or ZIP within a radius; only verified organizations post, via one-time email code.

### Dysarthria Speech Understanding | PyTorch, Whisper, wav2vec2

- Built the ASR evaluation harness and Whisper multi-task grid for dysarthric speech, run leave-one-speaker-out across 43 speakers: 10.44 MAE on intelligibility and 0.809 quadratic weighted kappa on severity.

## Publications

- Mongalo, G. (2026). An Explainable Machine Learning Approach and Provenance Registry for Real-Time Ransomware Detection in ICS. IEEE Big Data 2026, accepted, to appear Dec. 2026 (sole author).
- Kundu, R. K., Denton, M., Mongalo, G., et al. (2025). Securing Virtual Reality Experiences: Unveiling and Tackling Cybersickness Attacks With Explainable AI. IEEE Trans. Dependable Secure Comput., 22(6).

## Technical Skills

- **Languages**: Python, Swift, C / C++, SQL (Postgres), JavaScript, Java / C#
**Machine Learning**: PyTorch, scikit-learn, Hugging Face Transformers, Whisper, pandas, NumPy
**Frameworks**: SwiftUI, Flask, FastAPI, Socket.IO, React, Node.js
**Developer Tools**: Git, Docker, Slurm, AWS, Google Cloud Platform, Xcode
