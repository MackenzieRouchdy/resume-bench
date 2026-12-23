# Nakul Ashish Vasani
[email redacted] | Portfolio | [phone redacted] | LinkedIn | GitHub

## Work Experience

**RailTEC** – Data Engineering Intern/Graduate Research Assistant, Champaign (Apr. 2025 – Present)
*Run Selection & Quality Insights Dashboard (Looker Studio, BigQuery)*
*   Built a **Looker Studio dashboard** on a **BigQuery** database, processing ~25.9M tie-point rows, with interactive maps, date/mile-post filters, and smart buttons to visualize and select runs by length and data density (3,000+ points/mi).
*   Developed an enriched **BigQuery** view using **SQL** to compute per-run metrics (miles, point count, points/mi, completeness %) and consolidate analytics into a single source for driving dynamic dashboard visuals.
*   Segmented data into 1-mile bins via **SQL**, calculated each bin's point counts, and flagged `is_segment_dense` for 3,000+ points/mi, clearly highlighting the densest track sections for targeted analysis.
*   Engineered a **BigQuery sessionization** (80 min gap threshold) to merge overnight runs, treating 00:xx AM timestamps as prior-day, unifying point counts and date ranges for continuous run reporting and eliminating midnight splits.

*Railroad Component Quality Dashboard (Power BI, Azure Synapse, PySpark)*
*   Stood up an Azure data flow for **LiDAR data**: parsed XML to curated tables in **Azure Data Lake Storage/Synapse Analytics** and harmonized attributes across tracks, sectioning, and mileposts (incl. 1/10th & 1/100th MP).
*   Modeled component-health and proximity features in **PySpark**, generating clean, reusable datasets for ties, fasteners, spikes, anchors, tie plates, joint bars, and ballast/vegetation to support consistent quality analysis across corridors.
*   Published governed **Synapse** views (Parquet sources with ACLs) to enable self-serve analytics across production tracks.
*   Delivered an interactive **Power BI** report with milepost sliders and track-selection chips, enabling quick visualization of component defects, joint-bar gaps/bolts, and vegetation hotspots by location and distance to station.

*Track Health Indexes (Python, Azure, Power BI)*
*   Defined a **statistical framework** for rail health: derived **Fastener, Crosstie, and Ballast Health Indexes**, and a composite **Total Health Index** using rolling windows, tolerance-based merges, and weighted scoring on a 0–10 scale.
*   Normalized metrics with a shared distance baseline to ensure alignment and comparability across tracks.
*   Stored processed health datasets in **Azure Data Lake Storage (ADLS)** and exposed them for downstream visualization.
*   Built a **Power BI** strip-chart and mapping dashboard with threshold guides (6.5 / 2.5), enabling maintainers to quickly spot low-health segments, visualize problem locations in context, and prioritize field inspections with data-backed routing.

*Daily Responsibilities*
*   Facilitated **cloud-to-cloud data transfers** from external sources into **GCP buckets**, ensuring ingestion of new datasets.
*   Preprocessed and aligned incoming LiDAR datasets to maintain schema consistency and support downstream analytics work.
*   Managed **IAM access controls**, granting file- and service-level permissions for researchers and data consumers as needed.
*   Provided **technical support** to peers, including debugging assistance and troubleshooting for code and infrastructure issues.

**Prowess Consulting LLC** – Data Science Intern, Ahmedabad (Aug. 2023 – May 2024)
*   Automated an ETL pipeline using **AWS Glue**, extracting data from the NCUA website, storing it in **S3**, applying **Spark**-based transformations in **Glue** jobs, and loading tables into **RDS** (PostgreSQL) to build a scalable cloud data platform.
*   Built a Streamlit-Plotly **analytics dashboard** that unified credit union datasets, automated KPI reporting, and provided interactive visual insights, reducing manual analysis effort and improving decision-making speed for leadership teams.
*   Designed and deployed the Credit Union **LLM**, leveraging **generative AI** (ChatGPT API and Microsoft’s LIDA LLM) for automated data analysis, which improved data query response efficiency by 40%.

## Technical Skills
*   **Databases**: PostgreSQL, MySQL, BigQuery, SQL Server, MongoDB, Neo4j, InfluxDB
*   **Programming & Scripting**: Python (pandas, NumPy, scikit-learn, TensorFlow, Keras), R, SQL, Bash
*   **Cloud Technologies**: AWS (S3, Glue, RDS, EC2), GCP (Buckets, BigQuery, Cloud Run, Looker Studio, Colab Enterprise), Azure (Blob Storage, Data Lake, Synapse Analytics, Resource Groups, Virtual Machines, VPCs, NSGs)
*   **Other Tools**: Git, LangChain, Hugging Face, RAG, Docker, PySpark, Tableau, PowerBI, Looker Studio, ETL/ELT Pipelines

## Education
**University of Illinois, Urbana-Champaign** (Aug. 2024 – May 2026)
Master of Science in Information Management (Data Science and Analytics Pathway), GPA: 3.89

**Nirma University** (Oct. 2020 – May 2024)
Bachelor of Technology in Computer Science and Engineering, GPA: 3.36 (First class with Distinction)

## Research Publications & Certificates
*   **Federated Learning-aided LSTM Model for Price Prediction** — Electronic Research Archive, AIMS Press — DOI: 10.3934/era.2023330 (Oct 2023)
*   **CNN and Unmanned Aerial Vehicle-based Public Safety Framework for Life Protection** — International Journal of Communication Systems, John Wiley & Sons Inc. — DOI: 10.1002/dac.5545 (May 2023)
*   **Tableau Desktop Specialist Certificate**, Tableau (Score: 938/950) (Sept. 2023)
*   **Machine Learning Specialization Certificate**, Coursera (Stanford University) (Jan. 2023)
