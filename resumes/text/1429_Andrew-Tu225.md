# Andrew Tu

Toronto, ON | [linkedin.com/in/andrew-tu-b7b64733b](https://www.linkedin.com/in/andrew-tu-b7b64733b) | [github.com/Andrew-Tu225](https://github.com/Andrew-Tu225)

## Education

### University of Toronto — Bachelor of Science in Mathematics and Computer Science (September 2025 - May 2029)

Toronto, ON

- **GPA:** 3.97/4.0
- **Relevant Coursework:** Data Structures and Algorithms, Software Design, Computer Organization, Linear Algebra, Probability and Statistics

## Experience

### Undergraduate AI Researcher — Toronto, ON (May 2026 - August 2026)

Data Science Institute, University of Toronto

- Designed and built the multi-agent core of an AI math tutor with **LangChain**, using specialized agents for problem analysis, error diagnosis, and student-emotion detection, served through a **FastAPI** backend.
- Improved overall tutoring quality by **20%** over **GPT-5** across **4** rubric metrics on **100** olympiad-level math tutoring conversations, measured with an automated **LLM-as-a-judge** evaluation pipeline.
- Reduced tutor response latency by **30%** by running independent sub-agents concurrently with asynchronous I/O in the **FastAPI** backend.
- Co-authoring a research paper, *"Evaluation of Multi-Agent AI Math Tutor in Math Tutoring"*, targeting submission to the **Journal of Computers in Education**.

## Open Source & Activities

### [Mozilla Firefox - Open Source Contributor](https://bugzilla.mozilla.org/user_profile?user_id=796070) — University of Toronto Open Source Society | Python, Pytest, Selenium, React.js, GitHub Actions (September 2026 - Present)

Toronto, ON

- Expanded Firefox Desktop's automated test coverage with **7** end-to-end tests for media playback, address bar search, and HTTPS security, written in **Python/Pytest** with **Selenium**.
- Fixed an onboarding bug that broke Firefox Sync sign-in for new users by adding missing flow parameters to the **React** MultiStageAboutWelcome component; patch approved for landing.

### Scene3 - Engineering Developer — University of Toronto Machine Intelligence Student Team (UTMIST) | Python, PyTorch (November 2026 - Present)

Toronto, ON

- Working on stage 1 of **Scene3**, an 8-person project that reconstructs 3D scenes from 2D images in **Unity** through three stages: point-cloud generation, object detection, and scene reconstruction.
- Built a data pipeline that samples frames from videos and image sequences and converts them into input tensors for the **Speed3R** point-cloud model in **PyTorch**.

## Projects

### [Distributed Ticket Booking System](https://github.com/Andrew-Tu225/ticket-booking-microservice) | Java, Spring Boot, Kafka, MySQL, k6

- Built a ticket-booking backend of **Spring Boot** microservices (gateway, booking, inventory, orders) communicating through **Kafka**, sustaining **1,740 requests/s** at **159 ms p99** latency in k6 load tests.
- Prevented ticket overselling with atomic **MySQL** capacity updates, verified by a test where **500** simultaneous requests for a **100**-seat event produced exactly **100** orders.

### [Vesper - LinkedIn Content Automator](https://github.com/Andrew-Tu225/Vesper) | Python, FastAPI, Celery, Redis, PostgreSQL, React, OpenAI API

- Built an open-source tool that turns company updates in Slack into LinkedIn post drafts and sends them back to Slack for team approval, cutting post creation from ~**30** to ~**7** minutes (estimated).
- Designed a three-stage asynchronous LLM pipeline (Slack signal classification, context enrichment, and LinkedIn post generation) running as background jobs on **FastAPI**, **Celery**, **Redis**, and **PostgreSQL**.

### [Deep Transfer Learning for Satellite Land-Use Classification](https://github.com/Andrew-Tu225/deep-transfer-learning-for-land-use-paper-implementation) | Python, PyTorch, NumPy, Matplotlib

- Reproduced a peer-reviewed land-use classification study in **PyTorch** by fine-tuning ImageNet-pretrained **VGG16** and **Wide-ResNet-50** on **27K** satellite images, reaching **94.0%** validation accuracy vs. the paper's 98.1%.
- Wrote an error-analysis report on the **4–9 point** accuracy gap, ranking likely causes such as a duplicated log-softmax in the loss and black corners from rotation augmentation.

## Technical Skills

- **Languages**: Python, Java, TypeScript, JavaScript, SQL, HTML/CSS
**Libraries/Frameworks**: PyTorch, LangChain, FastAPI, Spring Boot, React.js, Next.js, Scikit-Learn, NumPy, Pandas
**Tools**: Git, GitHub Actions, Docker, PostgreSQL, Selenium, Claude Code
