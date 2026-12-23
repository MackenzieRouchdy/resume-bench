# Ryan Ye

[ryanmye.github.io](https://ryanmye.github.io) · [linkedin.com/in/rmy43](https://www.linkedin.com/in/rmy43) · [github.com/ryanmye](https://github.com/ryanmye)

## Education

### Cornell University — B.S. in Computer Science, College of Engineering, GPA 4.02 (Expected May 2028)

Ithaca, NY

- **Coursework:** Deep Learning, Computer Vision, Machine Learning, Computer System Organization (C), Algorithms, Data Structures, Networks, Functional Programming (OCaml), Discrete Math, Linear Algebra
- **Honors:** BURE Fellow, CIDA Grant Recipient, AIMI Junior Affiliate, 4-time AIME Qualifier, USACO Silver Division

## Technical Skills

- **Languages:** Python, Java, C/C++, TypeScript/JavaScript, OCaml
- **ML:** PyTorch, Hugging Face Transformers, PEFT, scikit-learn, NumPy, pandas, OpenCV, YOLO
- **Tools:** Git, GitHub Actions, SLURM/HPC, Playwright, React, Node.js, Claude API

## Research Experience

### Undergraduate Researcher, Sun Lab at Cornell University (PI: Jennifer Sun) (May 2025 – Present)

### Statistical validation for hypothesis discovery (BURE Fellow, AIMI Junior Affiliate) (Jun 2026 – Present)

- Across five AI discovery agents (500+ runs, 13 test settings with known ground truth), their own reports were 18 to 66% false; the held-out check cut that to at most 1.3% for every agent
- Implemented the check's randomization tests (p- and e-values, 11 claim types) and false discovery rate rules; built the Apptainer sandbox and SLURM runs for the agents; stress tests showed it can fail if held-out results leak

### Multi-lab video behavior recognition (MABe) (Feb 2026 – Present)

- Beat the frozen-backbone baseline on 9 of 15 lab datasets (13 of 15 on at least one split) by LoRA fine-tuning a video foundation model with a self-authored kinematic auxiliary loss; on one lab, video alone beat the pose-tracking ceiling
- Wrote and ran the 8-stage SLURM chain that took all 15 labs from raw video to evaluated 5-fold ensembles, staging up to 1.9 TB of features per lab on node-local NVMe; ran on Blackwell GPUs
- Switched the VideoPRISM backbone from JAX to a third-party PyTorch port and checked parity, which enabled LoRA fine-tuning; wrote the PyTorch training stage, video loader, and 21 unit tests

### Calf behavior monitoring (BURE Fellow, CIDA grant) (May 2025 – Present)

- Built a two-stage posture pipeline (YOLO11n detection, frozen DINO features) on 3,776 hand-labeled calf annotations from 14 pens and 6 cameras: F1 0.93 with 300 labels, 0.98 with 2,988; 0.93+ on unseen cameras, calves, and days
- Rebuilt the evaluation (time-blocked test set, McNemar tests with Holm correction, block bootstrap), overturning two earlier claims; self-supervised features beat supervised ImageNet ones by 0.11–0.12 F1 at 50–100 labels
- Benchmarked five vision-language models (Qwen, Gemma 3, Gemini 2.5 Pro, PaliGemma, NVLM) for ear-tag and pose recognition; built a Jupyter workflow for veterinary researchers; first-author manuscript in preparation

## Publications

- Z. Liu, **R. M. Ye**, Y. Sui, L. H. Yoon, A. Otopalik, Y. Yue, K. Branson, J. J. Sun. "Controlling false discoveries via auditing scientific agents." Agent Evaluation Science Symposium, 2026. **Best Paper Award**
- M. Marks, …, **R. M. Ye**, et al. "A community benchmark enables high-resolution, cross-lab quantification of mouse social behavior." Under review at *Science*, 2026
- **R. M. Ye**, M. Madureira Ferreira, J. J. Sun, F. A. Leal Yepes. "Automating pose detection in calves: a computer vision framework for non-invasive behavioral monitoring." Poster, ADSA 2026
- M. Madureira Ferreira, …, **R. M. Ye**, J. J. Sun, F. A. Leal Yepes. "A smarter lung ultrasonography solution for lung consolidation classification in dairy calves using a deep learning approach." *J. Dairy Sci.*, 2026

## Projects

### DoRA Re-Implementation and Evaluation — CS 4782 Deep Learning final project, 4-person team. PyTorch, Hugging Face PEFT (Spring 2026)

[GitHub](https://github.com/leonjiao5/cs4782-project)

- Team re-implementation of DoRA vs. LoRA on Qwen2.5-3B: trained on 7.5K problems, both ranked the right AMC12 answer first 38% of the time but generated it only 12–18%; more training data closed the gap
- Ran all HPC experiments; built the evaluation harness (logit probe, two-pass), data pipeline with leakage filter, and figures

### Worship Rig — [Site](https://ryanmye.github.io/worship-rig/) · [GitHub](https://github.com/ryanmye/worship-rig) (Sep 2026 – Present)

Personal project. Electron, JavaScript, Web Audio

- Built and shipped a Mac app that turns a MIDI keyboard into a keys rig for worship bands: 43 instruments, a key drone, setlists, per-sound EQ, and WAV recording, on a Web Audio engine that also renders offline for tests
- Added 1,000+ automated tests (Playwright), a GarageBand sample converter, and CI builds for Apple Silicon and Intel

## Leadership

**Basic Coding**, Co-Founder & President. Free coding classes for 300+ students in 8 states | Aug 2020 – Jun 2024
