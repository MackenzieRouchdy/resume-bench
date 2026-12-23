# Sri Akash Kadali

College Park, MD | [https://www.linkedin.com/in/sri-akash-kadali/](https://www.linkedin.com/in/sri-akash-kadali/) | [https://github.com/Akash-Kadali](https://github.com/Akash-Kadali)

## Education

### University of Maryland, College Park, United States — CGPA: 3.55/4 (August 2024 - May 2026)

Master of Science in Applied Machine Learning

- **Relevant Coursework:**

### Indian Institute of Information Technology, Vadodara, India — CGPA: 8.78/10 (December 2020- June 2024)

Bachelor of Technology in Computer Science and Engineering

- **Relevant Coursework:**

## Skills

- **Skill1:** a,b,c
**Skill2:** d,e,f
**Skill3:** xx
**Skill4:** xrs
**Skill5:** xxx

## Experience

### Machine Learning Engineer — Ayar Labs (May 2025 – August 2025)

Santa Clara, CA

- Shipped **VISDOM – Pixels to Reports**, an end-to-end visual inspection platform for photonic laser-die components that takes raw images to validated CSV/Excel reports with operator review.
- Designed a multi-stage pipeline: **YOLOv8** for die/laser/ID cropping → region slicing (*Critical, Body, Laser*) → **Transformer ensembles** (MaxViT/Swin/CoaT) for defect classification → OCR verification → reporting.
- Built dual OCR pathways: **YOLO-OCR** (detection+decoding) and a **CRNN+CTC** recognizer (32×128 grayscale, greedy decode, charset 0123456789ABCDEFG); reconciled predictions and flagged mismatches for human review.
- Achieved strong production accuracy on *Critical* region: ≥ **99% overall accuracy** with **96% recall** on minority classes; on a 3,500-image imbalanced test (3,200 good/300 bad) baseline misclassifications were ≈5; after rebalancing to stress recall, maintained ≥96% accuracy.
- Tackled severe imbalance (*e.g., Laser: 568 bad vs 33.2k good*) using **class weighting**, **Focal+CrossEntropy** hybrid, calibrated thresholds, and targeted augmentation; improved minority precision/recall while containing false positives.
- Showed why 3-class (*Critical: Good, Facet Damage, Foreign Material*) dropped to ~92%; recovered to ~**96%** via focal loss, weighted loss, and defect-aware augmentation.
- Observed 70–80% of errors repeat across runs; created **image-specific augmentation** (illumination, hue/brightness, micro-defect synthesis) to fix stubborn edge cases.
- Authored **laser-defect synthesis** tools: binary/normalized mask annotation, alpha-blending copy-paste, and experiments with **DFMGAN/CutPaste++** to boost scarce defect modes.
- Labeled/curated **100k+** region crops; enforced **no leakage** by shuffling and renaming across splits; evaluated multiple splits (80/10/10, 70/15/15, 60/20/20) and **K-Fold** for robustness.
- Standardized training across models (e.g., **MaxViT-512/CoaT/Swin**): label smoothing, freeze-then-unfreeze schedules, tuned LR, early stopping, and **confidence gating** at inference.
- Engineered **Modal** serverless GPU deployment (**T4**) with **volumes** for static weights, **FastAPI** endpoints for YOLO/CRNN/classifiers; optimized cold-start/concurrency and unit-tested health/readiness.
- Containerized pipeline with **Docker**; standardized coat_infer_laser.py as the canonical inference template (volumes, normalization option, thresholding, consistent logging).
- Built a **Flask** operator UI: folder selection (Body/Laser/Critical), paginated browsing, split-view for Laser halves, and **reclassification** workflow to correct human mislabels post-training.
- Delivered a **mismatch verification** web app: shows image + both OCR predictions; operator inputs final code; emits consolidated CSV for auditability.
- Automated **Drive-to-GPU-to-Drive** flow: OAuth to pull new images, run YOLO/OCR/classifiers, upload **final Excel/CSV** + thumbnails back to Google Drive; cleans temp files to control costs.
- Authored **drive_infer.py** jobs for both OCR systems; decoded YOLO boxes left-to-right into sequences; compared to filename ground truth; logged PASS/FAIL and confusion patterns.
- Created **production config** hygiene: .env based secrets, route tokens, structured **logging**, pagination, and input validation; added simple **auth guards** on write endpoints.
- Implemented **lighting-condition** awareness (3 dark / 4 light regimes): added condition-specific augmentation and considered per-condition heads to reduce domain shift.
- Built **dataset tools**: extended dataset_tool.py (mask co-transform, square/power-of-two packing, .npy mask saves) to prep GAN and classifier data consistently.
- Packaged demo builds and **operator-friendly** UX (keyboard shortcuts, zoom, undo stack, session save/resume); shipped **PWA-style** UI polish and Ayar-aligned theming.
- Led weekly **stakeholder demos** (hardware, operations, IT); translated failure modes into data or model fixes; proposed a **6-week** plan (extendable to 10) and executed milestones on time.
- Produced **board-ready slides** (metrics, pain→solution narrative, risk & cost controls) and documented the pipeline, metrics, and SOPs for handoff.
- Instituted **QA guardrails**: dataset versioning, seed control (random_state=42), input checksuming, and reproducible eval scripts; wrote **ablation** notebooks for design decisions.
- Planned a daily **8:00 AM** orchestrator: detect new uploads → crop → tri-classify → dual-OCR → mismatch UI → publish report; skip compute when no deltas.

### Machine Learning Intern — Remote, USA (July 2024 – December 2024)

Indian Institute of Technology, Indore

- Designed and deployed MaxViT-based models for histopathological image classification, achieving a 92% classification accuracy on large-scale medical datasets.
- Engineered Cascaded Deformable Transformer Layers (CDTL) to improve feature dependency modeling by 20%, optimizing AI workflows in medical imaging.
- Implemented Cascaded Deformable Self-Attention (CDSA) to enhance category-specific feature extraction by 18% across 10,000+ annotated medical images.
- Reduced model convergence time by 25% through integration of skip connections and deformable convolutions, enhancing computational efficiency for real-time applications.
- Developed classification pipelines for breast tumor analysis, achieving a 15% reduction in misclassification rates and an F1-score of 0.91, supporting accurate clinical decision-making.

### Machine Learning Intern — Jaipur, India (January 2024 – June 2024)

National Institute of Technology, Jaipur

- Designed and deployed MaxViT-based models for histopathological image classification, achieving a 92% classification accuracy on large-scale medical datasets.
- Engineered Cascaded Deformable Transformer Layers (CDTL) to improve feature dependency modeling by 20%, optimizing AI workflows in medical imaging.
- Implemented Cascaded Deformable Self-Attention (CDSA) to enhance category-specific feature extraction by 18% across 10,000+ annotated medical images.
- Reduced model convergence time by 25% through integration of skip connections and deformable convolutions, enhancing computational efficiency for real-time applications.
- Developed classification pipelines for breast tumor analysis, achieving a 15% reduction in misclassification rates and an F1-score of 0.91, supporting accurate clinical decision-making.

### Machine Learning Intern — Indore, India (May 2023 – December 2023)

Indian Institute of Technology, Indore

- Designed and implemented a DeBERTa-based architecture augmented with emotion embeddings and word-level attention mechanisms using Bi-LSTM for implicit hate speech detection, achieving a 5% improvement in F1-score over baseline models.
- Leveraged supervised contrastive learning to enhance feature representation, resulting in an 8% increase in classification accuracy on the IHSate and IHC datasets.
- Developed emotion synthesis pipelines incorporating sentiment features using the NRC Lexicon, contributing to a 6% boost in model precision.
- Applied extensive data augmentation techniques, including Replace Named Entities (RNE), Replace Scalar Adverbs (RSA), Back Translation (BT), and Generative Models (GM), leading to a 12% reduction in data sparsity.

## Achievements and Leadership

- Published *"CaDT-Net: Cascaded Deformable Transformer for Breast Cancer"* at ICONIP 2024, achieving 92% accuracy in image classification using **Neural Networks**.
- Awarded **Gold Medal for Academic Excellence** as the top B.Tech graduate.
- Represented IIIT Vadodara at the **G20 Summit, India**, managing logistics for 50+ delegates.
- Solved 100+ LeetCode problems, focusing on Graphs, DP, and System Design.
