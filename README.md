# Niresh | AI & Software Portfolio

A recruiter-facing portfolio built with Python and Streamlit, featuring verified academic and project work, a polished dark interface with restrained motion, and an optional local TF-IDF personal knowledge assistant.

> **Project status:** The public repository contains the Streamlit application, model utilities, tests, public portfolio profile, optimized portrait assets, and project documentation. The private Q&A dataset, evaluation questions, and fitted model remain local. The Profile, Education, and Family & Friends pages read `data/public_profile.json` from the repository.

## Portfolio overview

This repository now serves as Niresh's public engineering portfolio. It is organized for recruiters and technical reviewers who want to understand the developer, inspect selected work, review practical experience, and find contact links.

The Streamlit application includes these portfolio areas:

- **Home:** professional introduction, portfolio metrics, featured projects, and navigation.
- **About:** profile photograph, education summary, introduction, skills and career interests.
- **Skills:** grouped programming, AI/ML, NLP and developer-tool skills.
- **Projects:** project summaries, technology stacks, delivery status and available repository/demo links.
- **Experience:** internship and practical experience.
- **Education:** school results, semester GPA and reported CGPA.
- **Certifications:** NPTEL certification and reported score.
- **Achievements:** hackathon participation, award and extracurricular activities.
- **Contact:** owner-provided professional contact information and GitHub links.
- **AI Assistant / AI Lab:** optional local TF-IDF retrieval demonstration and architecture details.

The portfolio content is maintained in `data/public_profile.json`. The interface uses Streamlit 1.49 or newer for the current `width="stretch"` component API. The profile portrait and sidebar avatar are in `assets/`. Updating the JSON changes the portfolio without retraining the retrieval model.

## AI assistant overview

The optional AI assistant answers questions from a structured, locally stored knowledge base about profile, education, technical skills, projects and certifications.

The documented baseline uses Scikit-learn TF-IDF features to match a user's question against stored question examples and retrieve the associated answer. It is a **retrieval-based machine-learning application**, not a generative large language model. It does not use Qwen, a hosted LLM, or a paid inference API.

The interface uses a midnight-navy and violet visual system, a persistent portfolio sidebar, animated section entry, restrained card hover transitions, a responsive layout, and reduced-motion support. The AI chat is a feature within the portfolio rather than the landing page.

## What this project is intended to demonstrate

- Structuring personal knowledge as JSON Lines records.
- Fitting a text-vectorization and retrieval pipeline with Scikit-learn.
- Persisting and reloading a fitted model with Joblib.
- Retrieving stored answers from question similarity.
- Abstaining when a reliable match is unavailable.
- Integrating a local retrieval backend with a Streamlit application.
- Evaluating retrieval behaviour with held-out question phrasings and regression tests.
- Designing a usable AI-assistant interface with privacy-aware defaults.

## Featured work

| Project | Area | Status | Repository / Demo |
|---|---|---|---|
| SkillPath AI | Multi-agent career guidance | Deployed | [GitHub](https://github.com/NIRESH951/skillpath) · [Live demo](https://skillpath-mauve.vercel.app/#/profile) |
| Weather & News Briefing Agent | Automation and data integration | Public repository | [GitHub](https://github.com/NIRESH951/weatheragent) |
| ScamShield | Trust and safety | Hackathon prototype; Round 1 runner-up | Described in the Projects section |
| RoadIQ — Road Damage Detection | Computer vision | Hackathon prototype | Described in the Projects section |
| IntelliPDF | NLP and document summarization | Academic project | Described in the Projects section |
| ATLAS — RAG Document Assistant | Retrieval-augmented generation | Prototype | Described in the Projects section |
| SmartStudy | Learning technology | Academic software project | Described in the Projects section |

Descriptions and technology stacks are drawn from the information available in the project profile. Items without a public repository link are not presented as independently downloadable source code.

## Architecture

```mermaid
flowchart TD
    A[Personal knowledge records - JSONL] --> B[Dataset validation]
    B --> C[Question examples]
    C --> D[TF-IDF vectorizer fit]
    D --> E[Persist fitted retrieval model]
    F[User question] --> G[Question normalization]
    G --> H[TF-IDF transformation]
    H --> I[Similarity matching]
    E --> I
    I --> J{Match passes threshold?}
    J -- Yes --> K[Retrieve stored answer]
    J -- No --> L[Abstain: information unavailable]
    K --> M[Streamlit chat interface]
    L --> M
```

The implementation should keep the assistant's identity ("NIRESH Personal AI") separate from the person described by the knowledge base. For example, "What is your name?" should identify the assistant; "Who is Niresh?" should retrieve the profile record.

## Technology

| Layer | Technology | Role |
|---|---|---|
| Language | Python 3.12 | Application and model code |
| Interface | Streamlit | Local web application |
| Machine learning | Scikit-learn | TF-IDF representation and retrieval |
| Numerical libraries | NumPy / SciPy | Scientific-computing support |
| Model persistence | Joblib | Save and reload fitted artifacts |
| Knowledge format | JSON Lines | Structured question-and-answer records |
| Tests | Python unittest | Automated regression checks |

## User interface and experience

The intended interface is specified in **[UI_UX_DESIGN.md](./UI_UX_DESIGN.md)**.

The design direction is an original, Nebula-inspired dark workspace (without reusing Nebula branding or assets), with:

- A deep navy/charcoal canvas and restrained purple accents.
- A collapsible sidebar with New Chat, recent conversations, and navigation.
- A centered welcome state with an original neural-orb / AI mark.
- Four prompt cards for profile, education, projects, and certifications.
- A large rounded chat composer and readable conversation history.
- Dedicated Profile, Education, Projects, Certifications, and Model Details views.
- Visible retrieval status and source information where available.
- Privacy-aware defaults for personal information.

## Application sections

| Section | Purpose |
|---|---|
| AI Assistant | Ask questions and view retrieved answers |
| My Profile | Display verified profile information |
| Education | Present school and semester results |
| Projects | Present project details supported by records |
| Certifications | Present verified certification details |
| Family & Friends | Show the family and friend display details selected for the public portfolio |
| Model Details | Explain architecture, dataset state, and measured evaluation |
| Settings | Manage local preferences and conversation history |

The listed sections are wired into the current Streamlit navigation. Validate them in the browser after pulling the latest changes.

## Baseline development commands

Run commands from the project root (the directory containing `app.py` and `requirements-no-qwen.txt` after the source code is added).

### Create a virtual environment

**Windows PowerShell**
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements-no-qwen.txt
```

### Train, evaluate, and test

```bash
python train_niresh.py
python evaluate_niresh.py
python -m unittest discover -s tests -v
```

### Run the application

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in a browser. The commands above apply once the corresponding source files and local data are present.

## Public portfolio profile and portrait

The public Profile, Education, and Family & Friends views read the committed file:

```text
data/public_profile.json
assets/profile.webp
assets/profile_avatar.webp
```

The public JSON contains the profile, degree, college, school/semester results, owner-provided contact details, parent display names, and friend display names/general city where supplied. This information is deliberately visible in the public repository and on the public portfolio. Anyone can copy it.

The portrait files are committed in `assets/` and are publicly downloadable. The private Q&A dataset and fitted model remain excluded.

**Never add Aadhaar numbers, bank account numbers, passwords, API keys, or friends' private phone numbers.** The owner's email, mobile number, general location, and PIN code are published because the owner explicitly requested public visibility. Anyone can copy, index, or contact these details. Remove any field from `data/public_profile.json` if you no longer want it public. Family and friend display names are also public; do not add third-party contact numbers without their consent.

The public profile JSON also includes the friend display details currently provided (Siva's city, degree and institution; Kavin's name). Only publish third-party details with their permission. Friends' phone numbers are deliberately omitted. `dataset/local_profile.json` is an optional, separate local-only notes file and is not used by the public profile pages.

## Knowledge-base record format

The private dataset is expected to use one JSON object per line. A sanitized illustrative record looks like this:

```json
{"id":"sample-001","category":"Example","questions":["What is this example?","Tell me about the example."],"answer":"This is a fictional example record.","source":"Sample data"}
```

Use stable unique IDs, multiple natural phrasings, factual concise answers, and a source label. Do not put passwords, API keys, private contact details, government identifiers, or another person's personal data into the dataset without authorization.

## Privacy and repository hygiene

This project is intended to process personal information locally. Do not commit:

- The real `dataset/personal_data.jsonl`.
- Aadhaar numbers, bank account details, passwords, API keys, or friends' private phone numbers.
- Fitted model artifacts such as `models/*.joblib`, `*.pkl`, or `*.pickle`.
- Local training metadata if it contains personal or machine-specific information.
- Virtual environments, backups, exported ZIP files, logs, or secrets.
- Screenshots that expose private personal information.

Use the repository's `.gitignore` rules and inspect `git status` and the staged file list before every push. If secrets were committed previously, removing the current file is not enough to remove them from Git history; rotate exposed credentials and review repository history.

## Technical limitations and honest reporting

- TF-IDF retrieval matches text features; it does not understand or generate language like a generative LLM.
- Similarity scores are not automatically equivalent to answer accuracy.
- Performance must be reported using a representative held-out evaluation set.
- A memorized test question is not evidence of generalization.
- The system should abstain on weak or unsupported matches instead of confidently returning an unrelated answer.
- Do not claim 100% accuracy or production readiness without test evidence.
- Public deployment requires authentication, authorization, and deliberate privacy controls.

## Roadmap

- [ ] Add verified project screenshots and a short demonstration video.
- [ ] Add a reviewed resume PDF link if desired.
- [ ] Add a LinkedIn profile link after the owner supplies the correct URL.
- [ ] Continue testing retrieval accuracy with unseen questions.
- [ ] Review public contact details and third-party display information periodically.

Update this roadmap only when the relevant work has actually been completed and verified.

## Project explanation

NIRESH Personal AI is a local personal knowledge assistant built around a custom TF-IDF text-retrieval pipeline. Personal facts are organized into structured JSONL records with categories, question variations, answers, and source labels. The model fitting process learns a TF-IDF representation from the question examples and persists the fitted artefacts with Joblib. At inference time, the user's question is normalized and transformed using the fitted vectorizer, compared with stored question examples, and mapped to a candidate knowledge record. If the candidate clears the configured threshold, the corresponding stored answer is returned; otherwise, the system should abstain.

The project demonstrates data preparation, feature extraction, model fitting, serialization, similarity-based retrieval, evaluation, testing, local web integration, interface design, and privacy-aware handling of personal data. Its central engineering challenge is reliable retrieval—not generative text creation.

## License

No license has been selected. Unless a license is added, others should not assume they have permission to reuse, modify, or redistribute this project.
