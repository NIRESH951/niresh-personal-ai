# NIRESH Personal AI

> A local, dataset-driven personal knowledge assistant and portfolio interface built with Python, Streamlit, and a custom TF-IDF retrieval model.

**NIRESH Personal AI** is a personal knowledge assistant designed to answer questions from a curated knowledge base about a person's profile, education, skills, projects, and certifications. Instead of calling a hosted LLM or a paid AI API, the current implementation uses a locally fitted Scikit-learn TF-IDF text-retrieval pipeline and returns stored answers when it finds a sufficiently relevant match.

The project is also being developed as a polished personal portfolio experience, with a Nebula-inspired dark interface direction using original NIRESH branding.

---

## Contents

- [Project goals](#project-goals)
- [Key capabilities](#key-capabilities)
- [How it works](#how-it-works)
- [Technology stack](#technology-stack)
- [Project structure](#project-structure)
- [Getting started](#getting-started)
- [Train, evaluate, test, and run](#train-evaluate-test-and-run)
- [Knowledge-base format](#knowledge-base-format)
- [Privacy and security](#privacy-and-security)
- [Current limitations](#current-limitations)
- [Roadmap](#roadmap)
- [Project explanation for presentations](#project-explanation-for-presentations)

## Project goals

The project explores how a small, private, user-controlled dataset can power a useful personal question-answering assistant. Its goals are to:

1. Organize personal and academic information in a structured, maintainable knowledge base.
2. Fit a text-retrieval model directly on that knowledge base.
3. Retrieve relevant stored answers for natural-language questions.
4. Avoid inventing answers when the knowledge base does not contain reliable information.
5. Present the assistant through a clear, accessible web interface.
6. Make the model's retrieval-based architecture understandable and demonstrable in an academic or technical interview.

## Key capabilities

The repository's current project design includes the following components. Their exact availability should be checked against the source files and test results in the current branch before describing them as production-ready.

- **Personal knowledge base:** structured JSON Lines records with categories, example questions, answers, and source information.
- **Custom TF-IDF fitting:** learns a vocabulary and feature representation from the supplied question examples.
- **Question retrieval:** compares an incoming question with stored examples and selects a candidate record using the model's matching score.
- **Answer abstention:** can return an unavailable-information response when a reliable match is not found, according to the configured threshold.
- **Local inference:** answers using the saved model and local dataset; no hosted LLM or paid inference API is required by the documented baseline architecture.
- **Streamlit interface:** provides a browser-based interface for interacting with the assistant.
- **Evaluation and tests:** the project includes an evaluation script, an evaluation report, and a `tests/` directory. Run them locally and record the actual results; do not assume a passing status from file existence alone.

## How it works

The baseline retrieval workflow is:

```mermaid
flowchart TD
    A[User asks a question] --> B[Normalize question text]
    B --> C[Transform question with fitted TF-IDF vectorizer]
    C --> D[Compare with stored question examples]
    D --> E{Best match meets threshold?}
    E -- Yes --> F[Return answer from matched knowledge record]
    E -- No --> G[Return an unavailable-information response]
    F --> H[Show answer and available match metadata]
    G --> H
```

The model is **retrieval-based**, not generative. It does not compose new factual answers in the way a generative language model does. The quality of its answers depends on the coverage and quality of the supplied records, the question variations, the retrieval configuration, and the confidence threshold.

### Assistant identity versus profile identity

The assistant's identity and the person described by the knowledge base are different concepts:

- **Assistant identity:** NIRESH Personal AI.
- **Profile identity:** the individual whose verified information is stored in the local knowledge base.

Identity questions such as “What is your name?” should resolve to the assistant identity. Questions such as “Who is Niresh?” should retrieve the profile record. Keep this behaviour covered by automated tests as the application evolves.

## Technology stack

| Area | Technology | Purpose |
|---|---|---|
| Language | Python 3.12 | Application and model code |
| Web interface | Streamlit | Local browser-based application |
| Machine learning | Scikit-learn | TF-IDF feature fitting and text retrieval |
| Numerical processing | NumPy / SciPy | Supporting scientific-computing dependencies |
| Model persistence | Joblib | Save and reload the fitted retrieval model |
| Knowledge storage | JSONL | Structured question-and-answer records |
| Testing | Python `unittest` | Automated regression tests |

No Qwen model, pretrained LLM, or paid AI API is part of the documented baseline design.

## Project structure

The working project has been reported to contain the following files and directories. Some runtime folders are intentionally excluded from version control.

```text
NIRESH_PERSONAL_AI/
├── app.py                         # Streamlit application entry point
├── niresh_model.py                # Data loading, fitting, persistence, retrieval
├── train_niresh.py                # Fit and save the local retrieval model
├── evaluate_niresh.py             # Evaluate retrieval behaviour
├── chat_niresh.py                 # Command-line chat interface
├── requirements-no-qwen.txt       # Python dependencies
├── README.md                      # Project documentation
├── EVALUATION_REPORT.md           # Locally generated evaluation report
├── tests/                         # Automated tests
├── dataset/
│   ├── personal_data.jsonl        # PRIVATE: local personal knowledge base
│   └── personal_data.example.jsonl# Sanitized schema example
├── models/
│   ├── niresh_personal_ai.joblib  # PRIVATE: locally fitted model artifact
│   └── training_metadata.json     # Local training metadata
└── .venv/                         # Local Python environment (not committed)
```

The private dataset, fitted model, backups, virtual environment, and exported archives should remain on the local machine unless they have been deliberately reviewed and sanitized.

## Getting started

### 1. Requirements

- Windows, macOS, or Linux
- Python 3.12 recommended for the current development environment
- Git
- The project source files
- Your own authorized local knowledge-base file at `dataset/personal_data.jsonl`

### 2. Clone the repository

```bash
git clone https://github.com/<YOUR_GITHUB_USERNAME>/niresh-personal-ai.git
cd niresh-personal-ai
```

### 3. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can invoke the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r .\requirements-no-qwen.txt
```

**macOS / Linux:**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-no-qwen.txt
```

### 5. Add your private dataset locally

Create the `dataset/` directory if needed and place your own `personal_data.jsonl` file there. A sanitized schema example is provided at `dataset/personal_data.example.jsonl`.

The real personal dataset is intentionally not included in this public repository. The application may not be able to answer personal questions until you supply the matching local dataset and fit the model.

## Train, evaluate, test, and run

Run commands from the repository root, where `app.py` and `train_niresh.py` are located.

### Fit the retrieval model

```bash
python train_niresh.py
```

This should load the local knowledge records, prepare question examples, fit the configured text-retrieval representation, evaluate the training workflow as implemented, and save the model artifacts under `models/`.

### Evaluate retrieval behaviour

```bash
python evaluate_niresh.py
```

Review the generated output and `EVALUATION_REPORT.md`. Report the measured values from the current run. A similarity score is not the same as overall accuracy, and a successful answer to a memorized question is not evidence of general question-answering ability.

### Run automated tests

```bash
python -m unittest discover -s tests -v
```

### Start the Streamlit application

```bash
python -m streamlit run app.py
```

Streamlit normally serves the local application at:

```text
http://localhost:8501
```

Keep the terminal running while using the application. Press `Ctrl+C` in that terminal to stop the server.

## Knowledge-base format

The knowledge base uses JSON Lines: one JSON object per line. Each record should contain a stable ID, a category, several example questions, an answer, and a source label.

Example using fictional placeholder content only:

```json
{"id":"example-001","category":"Example category","questions":["What is the example item?","Tell me about the example item."],"answer":"This is sample answer text. Replace it with information you are authorized to store.","source":"Example data"}
```

Recommended practices:

- Use unique record IDs.
- Write multiple natural question variations for each record.
- Keep answers factual, concise, and internally consistent.
- Record the origin of information in the `source` field.
- Do not insert secrets, passwords, government identifiers, private contact details, or information about other people without permission.
- Validate the JSONL file before fitting the model.

## Privacy and security

This application is designed around personal information. Treat its dataset and model artifacts as private.

- **Do not commit** `dataset/personal_data.jsonl`.
- **Do not commit** `models/*.joblib` or other fitted model artifacts derived from personal records.
- Do not commit backups, exported ZIP files, `.env` files, credentials, or private screenshots.
- Keep the repository's example dataset fictional and sanitized.
- Review `git status` and staged file contents before every push.
- If you later deploy the app publicly, add authentication, authorization, and appropriate data-access controls first.
- A private repository is not a substitute for excluding unnecessary sensitive data from Git history.

The `.gitignore` file in this project pack excludes common sensitive and generated paths. Review it before the first commit.

## Current limitations

- The assistant retrieves stored answers; it is not a generative conversational model.
- Retrieval depends on the question examples and the quality of the knowledge base.
- A high similarity score does not, by itself, prove that the returned answer is correct.
- Unseen wording, ambiguous questions, spelling errors, or overlapping categories can cause incorrect matches.
- The UI redesign inspired by the supplied Nebula reference is a design direction; only describe it as implemented after the updated `app.py` has been built and tested.
- Do not advertise 100% accuracy or production-grade reliability without a representative held-out evaluation.

## Roadmap

- [ ] Verify assistant-identity and owner-profile intent separation.
- [ ] Improve normalization and question-variation coverage.
- [ ] Tune the retrieval abstention threshold using held-out examples.
- [ ] Expand independent evaluation and regression tests.
- [ ] Complete the original Nebula-inspired NIRESH interface with working navigation and chat history.
- [ ] Add privacy controls before any public deployment.
- [ ] Document reproducible evaluation results and a clean installation test.

Update this checklist only when each item is genuinely completed and verified.

## Project explanation for presentations

**NIRESH Personal AI is a local personal knowledge assistant built using a custom TF-IDF text-retrieval model.** Personal information is organized into structured JSONL records containing categories, question variations, answers, and source labels. During training, Scikit-learn fits the text vectorization pipeline on the question examples and the trained artifacts are saved locally with Joblib. During inference, a user question is transformed using the fitted representation and compared with the stored examples. If the best candidate meets the configured retrieval threshold, the application returns the corresponding stored answer; otherwise, it should abstain and state that the information is unavailable.

The project demonstrates dataset preparation, feature extraction, model fitting, persistence, similarity-based retrieval, confidence-aware answer selection, evaluation, testing, and web application integration. Its main engineering challenge is not generating fluent text; it is retrieving the right personal record reliably and avoiding unsupported answers.

## License

No license has been specified yet. Until a license is added, do not assume that others have permission to reuse, modify, or redistribute this project. Add a license only after choosing the terms you want to apply.
