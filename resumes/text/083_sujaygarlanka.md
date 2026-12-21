# Sujay Garlanka

Software Engineer | [sujaygarlanka.com](https://sujaygarlanka.com/) | [GitHub](https://github.com/sujaygarlanka) | [LinkedIn](https://www.linkedin.com/in/sujay-garlanka/) | sujay.garlanka@gmail.com

## Summary

A Software Engineer who has experience in robotics research through the development of action primitives for robots using algorithmic and distributed reinforcement learning approaches in simulation. Also, has 3 years of experience working with enterprise scale data processing, developing APIs and building heavily used open source SDKs. **A U.S. citizen and authorized to work for any U.S. employer.**

## Experience

### Graduate Student Researcher — Stanford Vision Lab (May 2023 - August 2024)

Palo Alto/Los Angeles, CA | [Detailed Write Up ...](https://sujaygarlanka.com/experience/svl/)

- Developed functionality for the open-source robotics simulator, [OmniGibson](https://behavior.stanford.edu/), built on Nvidia's IsaacSim simulation platform
- Sped up collision detection for robots in simulation by 20x, from 0.01 second per detection to 0.005, using IsaacSim low-level simulation primitives and forward kinematics when necessary. This feature is foundational to other features in OmniGibson.
- Developed algorithmic action primitives that use privileged information in the simulator for navigation and manipulation (grasping, placing inside/on top, opening and closing for prismatic and revolute joints)
- Developed action primitives using reinforcement learning. I helped create a distributed learning setup using gRPC and Docker. The setup includes a vector client environment running on a node for the RL learner that connects over the network to an N number of OmniGibson containerized environments on other nodes.
- Used the distributed setup to deploy RL experiments on a Slurm cluster with Stables Baselines 3 to train a policy and used Weights and Biases to track policy and computational performance
- Work used in publications BEHAVIOR-1K [1] and MoMaGen [2]

### Software Engineer — Box (August 2019 - June 2022)

Redwood City, CA

- Co-lead the migration and re-architecture of Box API data collection and report generation of 3.8 to 114 billion rows of data daily from cron jobs to Apache Spark jobs. This decreased compute time per cluster and increased system fault tolerance.
- Developed and maintained the open source Box SDKs in Github to allow developers to integrate with Box's API. Over 1.3 million API calls are made every minute through these SDKs.
- Worked with the Java, .NET, Python, Node.js, iOS content, iOS preview SDKs and a CLI.
- Worked on networking in the iOS content SDK by rewriting the network layer to reduce the SDK size by 70%, reducing writes to disk and adding support for video streaming.

## Publications

### [1] Behavior-1K: A human-centered, embodied ai benchmark with 1,000 everyday activities and realistic simulation

Chengshu Li, Ruohan Zhang, Josiah Wong, ... **Sujay Garlanka**, Li Fei-Fei, et al.

Best Paper Nominee in Conference on Robot Learning (CoRL), 2022 — [Paper](https://arxiv.org/abs/2403.09227), [Website](https://behavior.stanford.edu/index.html)

### [2] MoMaGen: Generating Demonstrations under Soft and Hard Constraints for Multi-Step Bimanual Mobile Manipulation

Chengshu Li, Mengdi Xu, Arpit Bahety, ... **Sujay Garlanka**, Li Fei-Fei, et al.

Robotics: Science and Systems (RSS) – Mobile Manipulation Workshop, 2025 — [Paper](https://openreview.net/pdf?id=qQZUkpAYKX), [Website](https://momagen-rss.github.io/)

## Skills

- **Programming:** Python, JavaScript, C++, Java, Swift, SQL, MATLAB, Bash
- **Libraries/Frameworks:** ROS2, PyTorch, NumPy, Stable Baselines 3, gRPC, Apache Spark, oclif CLI Framework, Mocha Testing Framework
- **Tools/Platforms:** Git, Travis CI, Jenkins, IsaacSim, Slurm, Weights and Biases, Docker

## Education

### Master of Science in Computer Science (Robotics) — University of Southern California (Aug. 2022 - Aug. 2024)

Los Angeles, CA

### Bachelor of Science in Electrical and Computer Engineering — Duke University (Aug. 2015 - May 2019)

Durham, NC

### Selected Coursework

Robotics and Dynamics, Autonomous Cyber-Physical Systems, Machine Learning, Artificial Intelligence, Analysis of Algorithms, Operating Systems, Advanced Computer Architecture, Embedded Systems, Ordinary and Partial Differential Equations

## References

- **[Cem Gokmen](https://www.linkedin.com/in/cgokmen/)**, Ph.D, Stanford — cgokmen@stanford.edu | [cemgokmen.com](https://www.cemgokmen.com/)
- **[Cary Cheng](https://www.linkedin.com/in/carycheng/)**, Software Architect, Stripe — ccheng@stripe.com | [in/carycheng](https://www.linkedin.com/in/carycheng/)
