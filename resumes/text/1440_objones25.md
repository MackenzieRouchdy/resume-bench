# Owen Beckett Jones

Santa Barbara, CA · · [github.com/objones25](https://github.com/objones25) · [owenbeckettjones.com](https://owenbeckettjones.com)

## Education

### University of California, Santa Barbara — M.S. Computer Science, GPA 4.00 (one quarter) (Expected June 2028)

- CMPSC 279 covers building AI agents that analyze, reproduce and discover software vulnerabilities by combining language models with security tools. For the final project, my team of five built an agent that searches C and C++ code for bugs and confirms each one by reproducing it on a clean build.
- CMPSC 291K covers the mathematical foundations of reinforcement learning for planning and control, along with learned dynamics models and imitation learning. For the final project, three classmates and I studied adaptive resets for massively parallel RL, methods that choose where thousands of simulated environments start each episode, and found they can make learning more efficient when rewards are sparse.
- CMPSC 291A covers how search engines retrieve and rank documents, from classical methods like BM25 to neural ranking and retrieval-augmented generation with LLMs. For the final project, two classmates and I reproduced [DeepRetrieval](https://owenbeckettjones.com/projects/deep-retrieval), which uses reinforcement learning to teach a language model to rewrite search queries, and tested whether changing how its reward counts repeated query terms affects what it learns.

### University of California, Los Angeles — B.S. Applied Mathematics, Cum Laude, GPA 3.92, Dean's Honors List (4 quarters) (Sept 2024)

Coursework: probability, statistics, optimization, numerical methods, linear algebra, machine learning

## Experience

### AI Systems Engineer, PlungeAI — Remote. One of 4 engineers at a pre-seed startup building an agentic workflow platform (Nov 2024 – Apr 2026)

- Built demo workflows for prospective clients and taught the marketing co-founder to run them, choosing what each demo showed so it stayed within what the product did reliably
- Worked directly with 2 clients, building custom workflows and agents for their use cases
- Co-designed CNL, a YAML workflow language that turns plain-English task descriptions into multi-agent workflows with sequential, parallel and nested steps on Cloudflare Workers
- Built the platform's MCP server, exposing its agents and workflows as tools in Claude Desktop and Cursor, and 20+ data adapters (Brave Search, Firecrawl, Tavily, Slack)

### Teaching Assistant, Department of Mathematics, UC Santa Barbara (Sept 2026 – Present)

- Lead four weekly discussion sections of Math 34B (calculus for life sciences) for students who mostly had not taken math in a year; choose the problems and break each one into steps so students reach the answer themselves
- Split each section into small groups to work problems together; in many sections students began explaining the work to one another
- TA for Math 4B (differential equations) in Winter 2027

## Projects

### Pokemon Red PPO — [owenbeckettjones.com/projects/pokemon-red-ppo](https://owenbeckettjones.com/projects/pokemon-red-ppo)

- Rebuilt PokemonRedExperiments, a well-known project that trains a PPO agent to play Pokemon Red, with my own game environment, rewards and training loop
- Across nine training runs, used Weights & Biases logs and saved game states to find where the agent got stuck, then worked out reward changes with Claude to get it past each one; one run sat in Cerulean Gym for 95M steps because nothing past it paid out
- The final agent beats two gyms and gets HM01 in 63 of 64 test episodes

### LLM From Scratch (learning project) — [github.com/objones25/llm-from-scratch](https://github.com/objones25/llm-from-scratch)

- After Stanford's online transformers course, built a small language model end to end to apply it: a 478M-parameter model with my own tokenizer, pretrained on 9.7B tokens, fine-tuned, and served as a chat demo on my site

## Skills

**Languages:** Python, TypeScript **LLM systems:** agents and tool calling, MCP servers, LangGraph, evals
**ML:** PyTorch, reinforcement learning, transformer training, Weights & Biases
**Tools:** Claude Code ([skills I've built and tested](https://github.com/objones25/claude-code-toolkit)), Cloudflare Workers, Docker, Git
