# Repository instructions

Start with the root README to locate the relevant project or standalone experiment. For project work, read its README and any relevant roadmap, hardware, decision, and experiment notes. Keep the repository self-contained so another agent can resume from the recorded evidence.

## Language

Use English for all repository content, including filenames and directories, code and identifiers, comments and docstrings, documentation, tests, logs, commits, branch names, issues, and pull requests. Use Spanish for conversations and lessons. Device display text may be in Spanish. Keep it separate from firmware logic when that is straightforward.

## Host tooling

Use pipx for user-level Python tool installations. Use uv for Desk Communicators host dependencies and track its pyproject.toml and uv.lock alongside the project. Use the relevant runtime and installation workflow for code that runs on a microcontroller.

## Public repository

This repository is public so experiments can be shared. Treat tracked files and Git history as publicly visible, including device logs, screenshots, photos, and configuration examples. Before committing, review the staged changes for sensitive information such as personal details, private network identifiers, and device identifiers unique to a physical unit. Use placeholders or redact sensitive values when documenting an experiment.

Keep passwords, tokens, API keys, private keys, and other credentials out of Git under any repository visibility.

## Mentoring and experiments

- Explain new electronics and embedded concepts before using them. Assume professional software development experience.
- Run one small experiment at a time. Review the result with the user before moving on. Invite a prediction before running an experiment when practical.
- Distinguish observations, hypotheses, and design choices. Verify board model and revision against vendor documentation before relying on a pinout, display controller, or electrical specification.
- For physical wiring, specify the pins, functions, voltage levels, and precautions using verified documentation.
- Explain planned firmware uploads and relevant system changes before executing them. Involve the user in decisions and keep the initial setup simple.
- Record actual setup, results, issues, and next steps. Update the project roadmap as work progresses, where one exists.
- Use small descriptive commits at coherent milestones. At session close, update relevant notes and propose pushing to the public GitHub repository.
