# Build notes

## 2026-12-29
Setup: installed Python 3.15.3, VS Code and Git 2.56.1. Created the hello-ai repo.

## First app: Hello AI
What it does: takes one question, sends it to Claude (Haiku 5.5), shows the answer.

Files
- app.py: the app itself
- requirements.txt: the add-ons it needs (streamlit, anthropic)
- .gitignore: keeps the key file off GitHub

Run it on my computer
- python -m pip install -r requirements.txt
- python -m streamlit run app.py
- Ctrl + C stops it

Put it online: share.streamlit.io, connected to this GitHub repo.
Update it: edit, Commit, Sync. Streamlit picks up the change.

Where the key lives: .streamlit/secrets.toml on my computer, and Secrets in Streamlit. Never in the code.

Problems and fixes
- "git is not recognized": closed and reopened VS Code after installing Git.