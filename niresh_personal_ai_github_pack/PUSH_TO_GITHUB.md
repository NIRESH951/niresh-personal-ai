# Push NIRESH Personal AI to GitHub

This guide assumes your local project root is the folder that contains `app.py`, `niresh_model.py`, and `requirements-no-qwen.txt`.

## 1. Copy the documentation files into your project

Copy these files from the documentation pack into your project root:

- `README.md`
- `.gitignore`
- `dataset/personal_data.example.jsonl`

Do not overwrite your real `dataset/personal_data.jsonl` with the example file.

## 2. Create an empty GitHub repository

In GitHub, create a new repository named `niresh-personal-ai` under your account. Choose Public only if you are comfortable making the source code and documentation visible. Keep personal records and trained model artifacts out of the repository either way.

When creating the remote repository, do **not** initialize it with a README, `.gitignore`, or license. Those files are already in your local project.

Repository URL:

```text
https://github.com/NIRESH951/niresh-personal-ai
```

## 3. Open PowerShell in the project root

```powershell
cd "$env:USERPROFILE\Downloads\NIRESH_PERSONAL_AI_NO_QWEN\NIRESH_PERSONAL_AI_NO_QWEN"
```

Confirm that this is the correct directory:

```powershell
Test-Path .\app.py
Test-Path .\niresh_model.py
Test-Path .\requirements-no-qwen.txt
```

All three commands should return `True`.

## 4. Initialize Git only if needed

```powershell
if (-not (Test-Path .\.git)) {
    git init
}
git branch -M main
```

## 5. Stage only the reviewed project files

Do not use `git add .` for the first push. Stage the application source, tests, dependency list, documentation, and sanitized example data explicitly:

```powershell
git add README.md .gitignore PUSH_TO_GITHUB.md

git add app.py niresh_model.py train_niresh.py chat_niresh.py evaluate_niresh.py requirements-no-qwen.txt

git add tests/
git add dataset/personal_data.example.jsonl
```

If `tests/` or the example dataset file does not exist, create/review it before staging or omit that line. Add `EVALUATION_REPORT.md` only after checking that it contains no personal or sensitive details.

## 6. Inspect the staged files before committing

```powershell
git status --short
git diff --cached --name-only
```

The staged list must **not** contain any of these:

- `dataset/personal_data.jsonl`
- `models/niresh_personal_ai.joblib`
- `models/training_metadata.json` if it includes local personal metadata
- `.venv/`
- `BACKUP_BEFORE_V4/`
- `NIRESH_PERSONAL_AI_EXPORT*/`
- `*.zip`
- `.env` or `.streamlit/secrets.toml`

If a sensitive file is already tracked from an earlier commit, `.gitignore` alone will not remove it from Git tracking. Unstage it and remove it from the index before pushing:

```powershell
git rm --cached dataset/personal_data.jsonl
git rm --cached models/niresh_personal_ai.joblib
```

Run only the commands for paths that are actually tracked. If sensitive files were committed previously, removing them in a new commit does not erase them from Git history; rotate exposed credentials and consider cleaning the history before making the repository public.

## 7. Commit and connect the remote

```powershell
git commit -m "Add NIRESH Personal AI application and documentation"
```

Check whether a remote already exists:

```powershell
git remote -v
```

If no `origin` is shown, add it:

```powershell
git remote add origin https://github.com/NIRESH951/niresh-personal-ai.git
```

If `origin` already points somewhere else, do not overwrite it blindly. Verify the URL first.

Push:

```powershell
git push -u origin main
```

## 8. Verify the repository

Open:

```text
https://github.com/NIRESH951/niresh-personal-ai
```

Check that the README renders and that the repository contains source code, tests, requirements, and the sanitized example dataset only. Confirm that no personal dataset or fitted model was uploaded.
