# ai-git-commit

Simple, production-ready structure for reading staged git diff.

## Folder structure

```text
.
├── ai_git_commit/
│   ├── __init__.py
│   ├── cli.py
│   └── git/
│       ├── __init__.py
│       └── diff_reader.py
└── main.py
```

## Phase 2: Read Git Diff

- Uses `subprocess` to run `git diff --staged`.
- Captures and decodes stdout/stderr safely (`utf-8`, `errors="replace"`).
- Handles edge case where no staged changes exist.

## Run

```bash
python main.py
```
