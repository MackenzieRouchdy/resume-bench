# Faycal Kilali

[github.com/faycalki](https://github.com/faycalki) | [linkedin.com/in/faycalkilali](https://www.linkedin.com/in/faycalkilali/) | [faycalkilali.com](https://www.faycalkilali.com/)

## Education

**Université de Montréal** – M.Sc. Computer Science – Montreal, QC | 2026 – 2028

- Focus: Artificial Intelligence (Machine Learning) – **Mila (Quebec AI Institute)**-affiliated coursework.
- **Graduate Tuition Scholarship:** $22,008 CAD (2026–2028)

**Mount Allison University** – B.Sc. (Hons) Computer Science and Mathematics – Sackville, NB | 2022 – 2026

- **Founder & President**, AI & Robotics Society | 2023–2026

  - Grew to **62 members**; recruited **3 faculty advisors** and secured hardware resources & funding for projects
  - Organized project plans and coordinated members around hands-on AI & robotics initiatives.

- **Co-Founder & VP**, Mature Students Club — led recruitment at club fairs, engaging **50+** prospective members; organized peer tutoring sessions in CS & mathematics. | 2023–2025

**Certifications:** *Machine Learning with Python* (IBM), *Object-Oriented Design* (UAlberta), *Microsoft Learn AI Skills* (Microsoft)

## Experience

**Teaching Assistant,** Université de Montréal – Montreal, QC | Sep 2026 – Present

- Run weekly **Mathematica/Wolfram Language** labs for undergraduate students, teaching functional & symbolic programming: expressions, lists, functions, recursion, iteration, differentiation, integration, and 2D/3D graphics
- Present and solve lab problems live and hold dedicated office hours, reinforcing computational thinking

**Founder & Full-Stack Developer,** AI Object Detection Framework and Educational Tool | May 2024 – Sep 2024
*Grant-funded entrepreneurial venture supported by Mount Allison University* – Sackville, NB | [GitHub](https://github.com/faycalki/object-detection-educator)

- Secured $5,000 for an AI-powered educational tool: $4,000 TD Ignite Grant and $1,000 third-place pitch award
- Implemented YOLOv10 object detection with a Flask backend, Streamlit web app, and Tkinter GUI in 243 languages
- Built image/video detection workflows and a multilingual educational game using translated object names; integrated REST APIs, multi-platform deployment, and technical documentation.

**Mathematics and Computer Science Peer Tutor,** Mount Allison University – Sackville, NB | Mar 2023 – Sep 2024

- Tutored 50+ students, with positive feedback; authorized tutor for Applied Calculus, Calculus 2, Discrete Structures, and Programming Techniques & Algorithms

**Technical Lead,** Greater Dorchester Moving Forward – Dorchester, NB | Jan 2023 – August 2023

- Spearheaded technology operations for a nonprofit, leading data collection, mapping, and software development
- Collaborated with other departments within the organization to integrate technical solutions relevant to the seated board

## Selected Projects

**NHL Expected-Goals Prediction & Model Serving** (team of 4) | Python, scikit-learn, Flask, W&B, pandas | [GitHub](https://github.com/faycalki/IFT-6758) | 2026

- Engineered distance, angle, and empty-net features from **519,000+ NHL shots** and trained logistic regression baselines, tracked and registered in **Weights & Biases**, reaching **0.71 ROC AUC** on a held-out season (team's best model: 0.77)
- Created **19 figures** on shot patterns and model quality (ROC, calibration), showing a 90%-accurate baseline never predicted a goal; fixed game-ID ranges in the NHL API extraction and removed playoff games from training data
- Built the **model-as-a-service**: a Flask inference API and Python client with live model swapping from the W&B registry, used by the Streamlit app my team containerized with Docker and deployed to **Google Cloud Run**
- Reviewed teammates' pull requests and enforced the branching workflow, keeping raw datasets out of version control

**Machine Learning Kaggle Competitions** (solo, graduate course) | Python, scikit-learn, pandas, Seaborn, PyTorch | 2026

- **LLM Refusal Prediction:** Predicted whether a language model refuses a request from 9 numeric features; explored interactions with correlation heatmaps and pair plots, then compared single-feature, feature-pair, polynomial, and MLP classifiers under stratified 5-fold cross-validation, raising macro F1 from 0.61 to **0.80**
- **Gravitational Lens Mass Estimation:** Directed AI tools to build a two-stage PyTorch U-Net/ResNet pipeline; ran GPU training and chose approaches, reaching 0.019 MAE vs. 0.129 mean baseline (**ranked 2nd on the public leaderboard**)

**Graduate ML & Data Science Coursework** | Python, PyTorch, Gymnasium/MuJoCo, NumPy, SciPy, NLTK, LIME | 2026

- **Reinforcement Learning:** Implemented REINFORCE, PPO's clipped objective, and a learned value baseline in a course framework; PPO reached a return of 1,420 on HalfCheetah where vanilla policy gradient failed to learn
- **NLP:** Wrote preprocessing and LIME explanations for a naive Bayes sentiment classifier on 50,000 reviews (87% accuracy)
- **ML Foundations & Statistics:** Implemented k-NN, Gaussian Bayes, logistic regression, perceptrons, decision trees, and random forests in NumPy from starter code; **hand-coded single-layer backpropagation** without autograd and derived it by hand for multilayer networks, reusing shared gradient terms; ran t-tests and permutation tests

**Content-Aware Enterprise Document Search & Management System** | Java, PostgreSQL, JDBC, Scrum | [GitHub](https://github.com/faycalki/Document-Search-and-Management-System) | 2025

- **Architected** a decoupled **MVC** system using **Dependency Injection** to reduce front-end/back-end coupling
- **Designed** a hybrid search: PostgreSQL tsvector metadata lookup (O(log n)) plus a custom Java regex engine for PDFs
- **Orchestrated** the team's **Agile/Scrum** workflow as **Technical Lead**, mentoring peers on Git and managing technical debt
- **Established** **DevOps** and documentation standards, authoring UML diagrams and configuring **CI/CD** pipelines (Gradle)

**Room Scanner & Voice Guidance System** | Python, YOLOv10, Raspberry Pi, Bash, Computer Vision | [GitHub](https://github.com/faycalki/room-scanner-rpi) | 2024

- Integrated computer vision with custom circuits (GPIO, LEDs, push-buttons) using hardware and software debouncing
- Developed real-time voice feedback on detected objects and their location to guide blind individuals
- Documented hardware schematics and software, with automated installation scripts for reproducible deployment

**Multi-Paradigm Wordle Puzzle Solver AI Agent** | Python, Streamlit, Information Theory, AI | [GitHub](https://github.com/faycalki/ai-vs-words) | 2024

- Built an agent combining four AI paradigms, using entropy and information gain to solve puzzles in 3–5 guesses
- Architected Streamlit visualization dashboard displaying real-time AI decision-making, with O(W2L) time complexity

**Multivariate Regression Framework** | Python, PyTorch, NumPy, Machine Learning, AI | [GitHub](https://github.com/faycalki/MultivariateRegression) | 2024

- Implemented gradient descent, L2 regularization (Ridge), and closed-form solutions in PyTorch and NumPy
- Ran and visualized five experiments on noise sensitivity, training set size, parameter complexity, and regularization

**Bayesian Network Inference (Variable Elimination)** | Python, NumPy, Probabilistic Graphical Models | [GitHub](https://github.com/faycalki/VariableEliminationAlgorithm) | 2024

- Implemented exact inference for discrete Bayesian networks: evidence restriction, factor products, and marginalization

**Dreamy Pastures (Multiplayer Board Game Engine)** | Java, UML, OOP, Multiplayer | [GitHub](https://github.com/faycalki/Dreamy-Pastures) | 2024

- Co-developed a turn-based game for up to 4 local players using OOP design patterns and UML documentation

**Open Source Video Games** | MBScript, Python, PHP | [Floris Evolved](https://steamcommunity.com/sharedfiles/filedetails/?id=582428582) | [Tainted Paths](https://steamcommunity.com/sharedfiles/filedetails/?id=1302156823) | [Medieval Conquests](https://steamcommunity.com/sharedfiles/filedetails/?id=770266833) | 2015-2019

- Founded and led development of three major game modifications with **314,000+ active subscribers** and **1.3+ million unique visitors** across platforms, achieving **90-95% positive ratings**
- Architected & developed approximately 100,000 lines of MBScript & Python code for game logic and modular systems
- Managed distributed volunteer teams over multiple years across translation, art, testing, and design

## Skills

**Programming Languages:** Python, Java, C, C++, Bash/Shell, MBScript, Assembly (MIPS, RISC-V), LaTeX, SQL, Wolfram Language
**Frameworks & Libraries:** PyTorch, TensorFlow, Keras, scikit-learn, XGBoost, NumPy, SciPy, pandas, Matplotlib, Seaborn, OpenCV, NLTK, LIME, Gymnasium/MuJoCo, YOLOv10, Flask, Streamlit, REST API, JDBC, PDFBox
**Tools & Platforms:** Git, GitHub, Weights & Biases, Docker, Jupyter, Conda, uv, Hydra, CUDA, PostgreSQL, AWS, Azure, Linux/Unix, Windows, Raspberry Pi, Arduino, Mathematica, Gradle, Figma, Unity, UML
**Machine Learning Methods:** Classification & regression (linear, ridge, lasso & logistic regression, perceptron, k-nearest neighbors, naive & Gaussian Bayes, support vector machines (SVMs), decision trees), kernel methods (kernel trick, Parzen windows), ensemble methods (bagging, random forests, AdaBoost, gradient boosting), clustering (k-means, hierarchical), density estimation, probabilistic graphical models (Bayesian networks), dimensionality reduction (PCA, SVD, t-SNE, UMAP, autoencoders), maximum likelihood & Bayesian inference
**Deep Learning & Computer Vision:** Multilayer perceptrons (MLPs), backpropagation, convolutional neural networks (CNNs, ResNet), batch normalization, dropout, learning-rate schedules, data augmentation, transfer & self-supervised learning, image filtering, edge detection & segmentation, vision transformers (ViT), vision-language models (VLMs)
**NLP, LLMs & Reinforcement Learning:** Text preprocessing, tokenization, TF-IDF, word embeddings, sentiment classification, attention & transformers (GPT-style decoders), LoRA, retrieval-augmented generation (RAG), LLM agents & tool calling, policy gradients (REINFORCE), proximal policy optimization (PPO), Q-learning
**ML Workflow, Optimization & Evaluation:** Problem formulation & success metrics, train/validation/test splitting, data leakage prevention, cross-validation (K-fold, stratified), hyperparameter tuning (grid & randomized search), stochastic gradient descent (SGD), Adam, L1/L2 regularization, early stopping, bias–variance decomposition, learning-curve diagnosis, model evaluation (macro F1, precision/recall, ROC AUC, calibration), error analysis, model interpretability, experiment tracking
**Data Science & Statistics:** API data collection, data quality assessment & cleaning, exploratory data analysis (EDA), data visualization, feature engineering & selection (filter, wrapper, embedded), missing-value imputation, outlier detection, feature scaling, categorical & target encoding, class imbalance (resampling, SMOTE), hypothesis testing (t-tests, ANOVA, Tukey HSD, Mann–Whitney U, chi-square), permutation tests, bootstrap confidence intervals, time-series forecasting (autoregression, ARIMA), graph learning (node embeddings)
**ML Systems & Deployment:** Model serving & inference APIs, model registries, virtualization & containerization, data- & model-parallel distributed training, GPU computing, cloud & serverless computing, performance monitoring, data drift detection, model retraining
**AI Foundations & Applications:** Information theory, AI agents (information-theoretic, model-based, goal-based, utility-based, logic-based), algorithmic bias & fairness metrics, AI applications in science & robotics
**Data Science & AI Coursework:** Fundamentals of Machine Learning, Data Science, Artificial Intelligence, Intro Data Science
**Mathematics:** Vector & Multivariable Calculus, Advanced Linear Algebra, Mathematical Modeling & Optimization, Probability & Statistics, Discrete Structures, Number Theory, Combinatorics, Mathematical Proofs, Real Analysis, Modern Algebra, Differential Equations, Physics
**Computer Science:** Software Design, Operating Systems, Advanced Data Structures & Algorithms, Database Systems, Computer Networks, Algorithm Analysis, Systems Programming, Digital Electronics & Signal Processing, Simulation & Modeling, Computer Architecture
**Software Engineering:** Object-Oriented Programming & Design (OOP), MVC Architecture, System Design, Parallel Processing, Procedural Programming, Logic Programming, Database Programming
**Algorithmic Paradigms:** Divide and Conquer, Greedy Algorithms, Dynamic Programming, Decrease and Conquer
**Domain Expertise:** Low-level programming, Game Engines, Security/Cryptography, Servers, GIS, Graphics, Haptics, VR/AR, GPU, CPU
**Embedded Systems & Hardware:** Hardware Design, Schematics, Debouncing, Automation **Methodologies:** Agile, Scrum, DevOps
**Languages:** English (Native), French, Standard Arabic (Professional), Saudi Arabic (Professional), Darija (Native)
