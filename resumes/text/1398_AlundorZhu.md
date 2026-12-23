# Ziqiang "Joe" Zhu

Davis, CA [linkedin.com/in/joe-zhu-032153259](https://linkedin.com/in/joe-zhu-032153259) [github.com/AlundorZhu](https://github.com/AlundorZhu) [alundorzhu.github.io](https://alundorzhu.github.io/)

## Education

Sept 2021 – June 2027 (expected), 6 cm
**University of California, Davis** – Davis, CA

- **M.S. Computer Science** (expected June 2027); **B.S. Computer Science** (Aug 2025), Minor in English, GPA 3.7/4.0
- **Coursework:** Operating Systems, Computer Architecture, Networks, Security, Machine Learning, Artificial Intelligence

## Experience

June 2024 – Present, 6 cm
**Graduate Research Assistant**, UC Davis CS Department – Davis, CA

Health care research for Type 1 diabetes and stroke rehabilitation with [Prof. Sam King](https://bob.cs.ucdavis.edu/).

Jan 2023 – Present, 6 cm
**Vision Mentor & Team Lead**, Cyclone RoboSub – Davis, CA

Lead the vision stack of an autonomous underwater vehicle (ROS, OpenCV, YOLO) and the team's capture/labeling/training tooling. Semifinals at RoboSub 2025 and 2026.

Sept 2025 – June 2026, 6 cm
**Teaching Assistant**, Computer Architecture – Davis, CA

Built the course autograder (Python + Logisim) returning specific, actionable errors instead of pass/fail; wrote and graded assignments and ran office hours.

June 2024 – Mar 2026, 6 cm
**Transit Operator**, Unitrans / ASUCD – Davis, CA

Operated a heavy-duty transit bus on a fixed schedule, ~50 passengers per hour, on a student-run team of 200+ drivers.

## Selected Projects

2026 – Present, 6 cm
**Formally Verified Insulin Pump Firmware** — Rust, Verus, no_std, embedded

- Verified the dosing core (~10k lines of Rust and proof, no unsafe, no floats) in Verus with zero assumes: a type invariant proves every delivered dose and accepted command passed the safety guard.
- Designed as a reference monitor: the dosing controller and all BLE requests are untrusted and mediated by one verified guard, so a swapped or faulty controller cannot exceed insulin-on-board or rate limits.
- Proved fail-safe suspend and overflow-free fixed-point arithmetic; trusted base is three hardware contracts (pump driver, clock, flash).

[github.com/AlundorZhu/CMORE-app](https://github.com/AlundorZhu/CMORE-app), 6 cm
**C-MORE Real-Time Clinical Scoring (iOS)** — Swift, CoreML, Vision, PyTorch

- Scores the Box and Blocks Test from video with **over 99% agreement** with physician scoring; fully on-device, no dropped frames at **60 fps** on an iPhone 15 Pro.

2023, 6 cm
**UNIX-style File System** — C++, pthreads

- Multithreaded file system over S3 put/get/delete: inode layout, directory traversal, and concurrent client sessions.

## Publications

**[TypeZero: Building Trustworthy Computer Systems for Human Augmentation.](https://alundorzhu.github.io/typezero.pdf)** *Ziqiang "Joe" Zhu*, Thomas Screven, Amanda Raybuck, Samuel T. King. [Sys4Health @ SOSP](https://konstantina-koliogeorgi.github.io/sys4health-sosp26/) 2026. [Talk](https://www.youtube.com/watch?v=rzzepjCeo5s&t=7835s)

**A Principled Framework for Safe Algorithm Updates in Automated Insulin Delivery Systems.** Thomas Screven, *Ziqiang "Joe" Zhu*, Deniz Cengiz, Rayhan A. Lal, Korey K. Hood, Samuel T. King. *Diabetes Technology & Therapeutics (DTT)*, 2026 (accepted); leading diabetes-technology journal. preprint doi: [10.48550/arXiv.2606.13882](https://doi.org/10.48550/arXiv.2606.13882)

**C-MORE: Computer Vision for Movement Observation and Recovery Enhancement — Box and Blocks Test.** Jun Min Kim, *Ziqiang "Joe" Zhu*, Hari Venugopalan, Vicky Chan, Matthew K. Farrens, Samuel T. King, Andria J. Farrens. *Bioengineering* 13(6):602, 2026. doi: [10.3390/bioengineering13060602](https://doi.org/10.3390/bioengineering13060602)

**Markerless Motion Capture Enhances Clinical Assessments: Preliminary Validation with the Box and Blocks Test.** Andria Farrens, Vicky Chan, Luis Garcia-Fernandez, *Ziqiang "Joe" Zhu*, Jun Min Kim, Matthew K. Farrens, Samuel T. King. *ICORR* 2025, pp. 1506–1511. doi: [10.1109/ICORR66766.2025.11063098](https://doi.org/10.1109/ICORR66766.2025.11063098)

## Skills

**Languages:** Rust, Swift, Go, Python, C++, C

**Systems & Tools:** Verus, Kani, nRF5340, ESP32, Linux, Docker, Git, concurrency, ROS, CoreML

**ML & Vision:** PyTorch, TensorFlow/Keras, Ultralytics YOLO, SAM 2/3, OpenCV, MediaPipe, NumPy

**Awards:** UC Davis Dean's List — Fall 2021, Winter 2022, Spring 2022, Spring 2024
