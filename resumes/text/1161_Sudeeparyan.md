# Annie Prasanna Manoharan

[https://annie0159.github.io/Portfolio/](https://annie0159.github.io/Portfolio/) | [https://github.com/Annie0159](https://github.com/Annie0159)

## Education

### University of Arkansas — Master of Science in Computer Engineering (Aug 2024 – May 2026)

Fayetteville, AR

**Coursework:** Algorithms, Database Management Systems, Advanced DBMS, Data Mining, Artificial Intelligence, Machine Learning, Image Processing, Privacy Enhancing Techniques

### Sri Ramakrishna Engineering College — Bachelor of Engineering in Electronics and Communication (Aug 2019 – May 2023)

India

## Technical Skills

**Languages:** Python, SQL, C#, C++, Java, C
**Data Engineering:** Apache Kafka, Apache Flink, Flink SQL, Apache Airflow, ClickHouse, Databricks, Apache Spark, Delta Lake, PostgreSQL, SQL Server, MySQL, Azure SQL, ETL/ELT, data validation
**Machine Learning and AI:** PyTorch, Scikit-learn, Pandas, NumPy, computer vision, object detection and tracking, LSTM, LangChain, FAISS, RAG, Ollama, Llama 3.2, Streamlit, Flask
**Cloud and Tools:** AWS Glue, AWS Lambda, Amazon EMR, Amazon S3, Docker, Linux, Git, Jira, Grafana, LabVIEW, NI TestStand

## Professional Experience

### Data Engineering Intern — InsOps Inc. (Jul 2024 – Present)

Chicago, Illinois

- Developed data pipelines in AWS using AWS Glue, Lambda, EMR, SQL, and Apache Airflow for orchestration, with S3 cloud storage, for scalable data ingestion, transformation, validation, and analytics
- Built data workflows integrating SQL Server, Azure SQL, AWS S3, and cloud databases, preparing structured datasets for downstream data science and analytics

### Teaching Assistant — Fayetteville, AR (Sep 2024 – May 2026)

University of Arkansas, Dept. of Computer Science and Engineering

- Supported 100+ students in Programming Foundations through laboratory instruction, debugging assistance, and mentorship in C++ programming fundamentals

### Research Assistant — Fayetteville, AR (Sep 2024 – Jan 2026)

AICV Lab, University of Arkansas

- Built reusable preprocessing workflows to segment, organize, and transform raw image/video data into structured inputs for downstream processing and evaluation
- Evaluated results using mAP, MOTA, IDF1, PSNR, SSIM, and FID

### Project Engineer — Soliton Technologies (Jun 2023 – Jun 2024)

India

- Designed and developed a C# WPF desktop application integrating C#, Python, and LabVIEW-based test workflows to streamline application usage and improve test automation
- Developed customized software solutions for Dräger as the sole developer, automating approximately 94% of manual test cases while meeting medical-device quality and validation requirements

## Projects

**Real-Time Medical IoT Analytics Platform** | *Apache Kafka, Apache Flink, Flink SQL, Python, ClickHouse, Grafana*

- Developed an end-to-end, sub-second latency streaming platform using Apache Flink SQL and Apache Kafka to ingest, process, and score high-frequency medical IoT device data
- Implemented temporal Flink OVER windows partitioned by device ID to compute rolling Z-scores over 5-second sliding intervals, applying custom watermark delay strategies to handle out-of-order streams
- Designed ClickHouse MergeTree schemas sorted by composite keys to align disk layout with clinical query patterns, with an optimized Python multi-topic batch consumer isolating ingestion

**Resume Classification Model** | *Python, Scikit-learn, Pandas, TF-IDF, Logistic Regression, Flask*

- Built an end-to-end NLP classification pipeline using TF-IDF feature extraction and Logistic Regression across 25 job-role categories from 962 unstructured resumes
- Achieved 89.48% test accuracy and 88% macro F1 across 193 held-out test samples
- Deployed the model through a Flask REST API for real-time prediction
