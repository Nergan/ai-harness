---
name: repo-bootstrap
description: "Choose a tech stack, scaffold companion files, and set up GitHub Actions releases and mirrors when creating a new project or auditing repository completeness. Skip for experiments inside other/."
---

# New Project & Repository Standards

Apply these standards when starting a new project, splitting out a new service/repository, or bringing an existing repository up to standard (skip everything inside `other/`).

## 1. Choosing a Tech Stack (New Projects Only)

Pick technologies by **safety, reliability, and technical fit**, not because a stack happens to be popular for similar projects. Never rewrite existing projects onto another stack unless explicitly asked.

- **Web / JS ecosystem:** TypeScript over plain JavaScript.
- **Systems / native / performance-critical:** Rust over C/C++.
- **Mobile & desktop UI:** Flutter / Dart.
- **JVM ecosystem:** Kotlin over Java (keep Java only where tooling requires it, such as specific Mixin targets).
- **General backend (no special constraints):** Go.

Before designing from scratch, inspect similar projects in the workspace root (excluding `other/`) to reuse proven project layouts, libraries, and workflows.

## 2. Repository Completeness

- **Visibility & license:** Public GitHub repository by default, with an **MPL-2.0** `LICENSE` file by default.
- **Companion files:** Include `README.md` (English) and `README.ru.md` (Russian) with cross-language links at the top, `.gitignore`, `LICENSE`, and a concise project-specific `AGENTS.md`.
- **Human writing style:** Write `README.md`, `README.ru.md`, website text, and user-facing docs in natural, readable human language — no compressed telegraphic shorthand.

## 3. GitHub-First Automation & Mirrors

- Local machine is for writing and testing; automate builds, releases, deployments, and cross-platform distribution through **GitHub Actions** wherever practical (without over-engineering).
- Set up repository mirroring from GitHub to **GitLab, Codeberg, and Tangled** via GitHub Actions (do **not** set up Gitea). Copy the exact working mirror workflow pattern from an existing sibling repository in `projects/`.