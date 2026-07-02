<p align="center">
  <img src="https://img.shields.io/badge/Language-Python%203.10%2B-blue?style=for-the-badge&logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/Topic-Environments%20%26%20Dependencies-red?style=for-the-badge" alt="Environments">
  <img src="https://img.shields.io/badge/Linter-Flake8-green?style=for-the-badge" alt="Flake8 Standard">
  <img src="https://img.shields.io/badge/Type%20Checking-Mypy-orange?style=for-the-badge" alt="Mypy Checked">
</p>

# The Matrix — Welcome to the Real World of Data Engineering

**42 Málaga** | **Author:** jmesa-ci
**Version:** 3.0

## 📖 Summary

You've taken the red pill. Now it's time to learn how to architect data systems in
the real world. This project builds the survival toolkit every data engineer needs:
detecting and creating **virtual environments**, managing **dependencies** with
both `pip` and `Poetry`, and handling **configuration/secrets** safely through
environment variables and `.env` files.

Each exercise is an independent mission: entering an isolated Python environment,
loading external packages for a small data-analysis pipeline, and reading secure
runtime configuration the way a real application would.

## 🛠 Requirements

- Python 3.10+
- Code respects `flake8` linter standards
- All code includes comprehensive type annotations (checked with `mypy`)
- Exception handling protects the program from crashing on bad/missing data
- All standard classes, collections, and built-in functions are authorized
- Programs must be tested in different environments (with/without a virtualenv,
  with/without dependencies installed)
- **Exception for ex1**: `flake8`/`mypy` import errors are tolerated, since the
  exercise deliberately imports packages that may not be installed

## 📂 Project Structure

```
.
├── ex0/
│   └── construct.py       # Exercise 0: Entering the Matrix
├── ex1/
│   ├── loading.py         # Exercise 1: Loading Programs
│   ├── requirements.txt
│   └── pyproject.toml
├── ex2/
│   ├── oracle.py          # Exercise 2: Accessing the Mainframe
│   ├── requirements.txt
│   ├── .env.example
│   └── .gitignore
└── README.md
```

## 🌱 Exercises

### Exercise 0 — Entering the Matrix (`construct.py`)
Detects whether the script is running inside a **virtual environment**, comparing
`sys.prefix` against `sys.base_prefix`. Outside a venv, it warns that the global
environment is exposed and prints step-by-step instructions to create and
activate one (`python -m venv matrix_env`). Inside a venv, it reports the active
Python executable, the environment name and path, and the package installation
directory via `site.getsitepackages()`. No virtual environment is committed to
the repository — it can always be recreated with the printed instructions.

### Exercise 1 — Loading Programs (`loading.py`)
A small data-analysis pipeline that demonstrates **dependency management** with
both `pip` (`requirements.txt`) and `Poetry` (`pyproject.toml`). It dynamically
checks for `pandas`, `numpy`, and `matplotlib` via `importlib`, reporting each
package's installed version and purpose, and prints clear installation
instructions for both `pip install -r requirements.txt` and `poetry install` if
anything is missing. Once dependencies are present, it generates a simulated
dataset with `numpy` (never hardcoded lists), processes it with `pandas`, and
plots a cumulative signal with `matplotlib`, saving the result to
`matrix_analysis.png`.

### Exercise 2 — Accessing the Mainframe (`oracle.py`)
A secure configuration reader built around `python-dotenv` and environment
variables, covering `MATRIX_MODE`, `DATABASE_URL`, `API_KEY`, `LOG_LEVEL`, and
`ZION_ENDPOINT`. It loads `.env` for local development while letting real
environment variables override it, reports the resolved configuration and
connection status for each variable, and runs a small security checklist —
confirming no secrets are hardcoded and that `.env` is properly excluded from
version control via `.gitignore`. `.env.example` documents every expected
variable without exposing real secrets.

## ▶️ Usage

```bash
# Exercise 0
python3 ex0/construct.py

# Exercise 1
pip install -r ex1/requirements.txt      # or: poetry install
python3 ex1/loading.py

# Exercise 2
cp ex2/.env.example ex2/.env             # then edit .env with real values
python3 ex2/oracle.py
```

## ✅ Checks

```bash
flake8 .
mypy .
```

## 🤖 AI Usage Notice

In line with the project's AI Instructions chapter, any AI-assisted code in this
repository was reviewed, tested, and fully understood before submission. AI was
used to reduce repetitive tasks and support learning, not to replace
understanding of the underlying concepts: virtual environment isolation,
pip/Poetry dependency management, and secure configuration via environment
variables.
