# Development Environment Setup

## Operating Environment
- OS: Windows
- Code Editor: Visual Studio Code
- Python Version: 3.14.7
- Virtual Environment: `.venv`
- Version Control: Git and GitHub Desktop

## VS Code Extensions
- Python (Microsoft)
- Pylance (Microsoft)

## Virtual Environment Setup

Create the environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Verify Python:

```powershell
python --version
```

## Running Python Files

```powershell
python filename.py
```

## Dependency Management

Project dependencies are documented in the root `requirements.txt` file.

Install dependencies when required:

```powershell
python -m pip install -r requirements.txt
```

---

This document records the development environment used for this Data Analytics learning portfolio.