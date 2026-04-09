# Contributing Guide

Thank you for your interest in contributing to this project.

## Development Setup

1. Fork the repository.
2. Clone your fork locally.
3. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Contribution Workflow

1. Create a feature branch:
   ```bash
   git checkout -b feature/short-description
   ```
2. Make focused, minimal changes.
3. Test your changes locally.
4. Commit with clear messages.
5. Open a pull request with:
   - what changed
   - why it changed
   - how it was tested

## Coding Standards

- Use clear function names and small functions.
- Keep CLI behavior backward-compatible where possible.
- Avoid committing large generated files unless required for project artifacts.

## Pull Request Checklist

- [ ] Code runs without errors.
- [ ] Documentation is updated (if behavior changed).
- [ ] No sensitive or personal data is included.
- [ ] Commit messages are meaningful.
