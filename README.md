# Software Engineering CV Dataset & Recruiter Bench (`resume-bench`)

A collection of **1,704 publicly available software engineering CVs/resumes** plus a **CLI and local Web UI** powered by `@openai/codex-sdk` that shuffles your CV blindly into a peer cohort and simulates an AI recruiter screening the folder for a job description.

## Quickstart

Requires Node.js 20+ and an authenticated Codex CLI / `CODEX_API_KEY` (or `OPENAI_API_KEY`).

```bash
npm install

# Launch the local Web UI (http://127.0.0.1:3131)
npm run web

# Or run from the CLI
npm run cli -- stats
npm run cli -- run --cv path/to/your_cv.pdf --jd path/to/job.txt --level new_grad --track backend --pool 40 --top 5
```

## Add Your CV

Want your CV in the dataset? Open a pull request from your own GitHub account:

1. Fork the repo and create a branch.
2. Add two files, using the next free ID (for example `1705`) and your GitHub username:
   - `resumes/raw/<id>_<username>.<ext>`: your original CV (`.pdf`, `.md`, `.tex`, `.json`, `.yaml`)
   - `resumes/text/<id>_<username>.md`: the same content as clean Markdown
3. Open a PR and include in the description:
   - **Level**: `intern`, `new_grad`, `junior`, `mid`, `senior`, `staff_plus` or `manager`
   - **Tracks** (one or more): `backend`, `frontend`, `fullstack`, `ml_ai`, `infra_devops`, `mobile`, `systems`, `data`, `security`
   - **Years of experience** and your **top skills**
   - A line confirming that this is your own CV and you agree to it being public in this dataset

You don't need to edit `manifest.json`. A maintainer will add your entry, and may change the ID if someone else has taken it.

Please submit only your own, real software engineering CV, limited to one per person.

> **Before you submit:** a PR is public as soon as you open it, and copies can persist in forks and caches even if the CV is removed later. Remove your phone number, home address and anything else you don't want public from **both** files.

## Removal / Opt-Out

All CVs in this repository were collected from publicly accessible GitHub repositories. If your CV is included and you would like it removed, you can use any of the following options:

1. **Open a GitHub Issue**: Submit a [CV Removal Request](https://github.com/MackenzieRouchdy/resume-bench/issues/new?template=cv-removal.yml) with your GitHub username or CV ID.
2. **Open a Pull Request**: Run `python3 scripts/remove_cv.py <your-github-username>` and open a PR with the changes.

Upon request, your files will be deleted from the repository and purged from git history promptly.

## Structure

- `resumes/raw/` — Original source files as published by each engineer. unchanged except that email addresses, phone numbers, street addresses and birth dates are redacted
- `resumes/text/` — Clean GitHub Flavored Markdown (`.md`) versions of all 1,704 CVs, formatted to render properly in any Markdown viewer while preserving all content
- `manifest.json` — Structured index mapping each CV ID to its source repository, public URL, raw file, Markdown file, character count, SHA-256 hash, seniority `level`, engineering `tracks`, estimated `years_experience`, top `skills`, `detected_roles`, and `region` (`north_america`, `other` or `unknown`)

## Dataset Breakdown

### By Seniority Level

| Level | Count |
| --- | ---: |
| `intern` | 437 |
| `new_grad` | 439 |
| `junior` | 104 |
| `mid` | 133 |
| `senior` | 348 |
| `staff_plus` | 200 |
| `manager` | 43 |
| **Total** | **1,704** |

### By Region

Estimated from the places named in each CV.

| Region | Count |
| --- | ---: |
| `north_america` | 1,044 |
| `other` | 479 |
| `unknown` | 181 |

### By Engineering Track (multi-label)

| Track | Count |
| --- | ---: |
| `backend` | 1,111 |
| `fullstack` | 908 |
| `infra_devops` | 495 |
| `ml_ai` | 772 |
| `frontend` | 346 |
| `systems` | 370 |
| `data` | 286 |
| `mobile` | 140 |
| `security` | 108 |

### By Source Format

| Format | Count | Notes |
| --- | ---: | --- |
| Markdown (`.md`) | 550 | Original `.md` in `raw/`, cleaned GFM Markdown in `text/` |
| JSON Resume (`.json`) | 375 | Original `.json` in `raw/`, rendered to clean Markdown in `text/` |
| YAML / RenderCV (`.yaml` / `.yml`) | 146 | Original YAML in `raw/`, rendered to clean Markdown in `text/` |
| PDF (`.pdf`) | 37 | Original `.pdf` in `raw/`, extracted & formatted as clean Markdown in `text/` |
| LaTeX (`.tex`) | 575 | Original `.tex` in `raw/`, converted to clean Markdown in `text/` |
| Typst (`.typ`) | 20 | Original `.typ` in `raw/`, converted to clean Markdown in `text/` |
| Textile (`.textile`) | 1 | Original `.textile` in `raw/`, converted to clean Markdown in `text/` |
| **Total** | **1,704** | **1,704 unique authors, 1,704 unique content hashes** |

## Collection & Filtering Criteria

- **Publicly accessible only**: Every file was downloaded via an unauthenticated `GET` to its public `raw.githubusercontent.com` URL from a non-private repository.
- **Software engineering relevance**: Verified to contain software engineering roles (e.g., Software Engineer, Backend/Frontend/Full-Stack Engineer, Staff/Principal Engineer, SRE/DevOps, Systems/Platform/ML/Mobile Engineer), standard resume sections, and software engineering technologies.
- **Authenticity & deduplication**: Filtered out templates, theme demos, placeholder/sample resumes, and duplicate content; capped at 1 CV per GitHub owner.
- **Early-career expansion (`1001`–`1704`)**: Bachelor's and master's students and 2025–2026 graduates in software fields at US and Canadian schools. High school and PhD students are excluded, as are CVs containing instructions aimed at AI reviewers. Selection and tagging are automatic, so expect a small share of mistakes.

### Collecting More

`scripts/collect_early_career.py` searches GitHub and writes redacted candidates to `candidates/` (git-ignored) for review. `scripts/import_candidates.py` then converts, checks and tags them, and adds them to the dataset. Both explain their options at the top of the file.

`scripts/redact_cvs.py` redacts contact details in CVs that are already in the dataset. Run it with `--check` to list files that still need it.
