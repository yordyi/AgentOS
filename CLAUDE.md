# CLAUDE.md — AgentOS

This file provides guidance for AI assistants (and developers) working on the AgentOS repository.

## Project Overview

AgentOS is an agent operating system project. The repository is currently in its initial bootstrapping phase.

## Repository Structure

```
AgentOS/
├── CLAUDE.md              # AI assistant guidance (this file)
├── app.py                 # Flask application entrypoint
├── requirements.txt       # Python dependencies
├── data/
│   └── agents.json        # Mock agent data store
├── static/
│   ├── css/style.css      # All styles
│   └── js/app.js          # Client-side JavaScript
└── templates/
    ├── base.html           # Shared layout
    ├── dashboard.html      # Dashboard overview
    ├── agents.html         # Agent list
    ├── agent_detail.html   # Agent detail view
    └── agent_create.html   # Create agent form
```

## Development Workflow

### Branch Conventions

- Feature branches follow the pattern: `claude/<description>-<id>` or `feature/<description>`
- Always develop on your designated feature branch, never push directly to `main`
- Write clear, descriptive commit messages summarizing the "why" not just the "what"

### Git Operations

- Push with: `git push -u origin <branch-name>`
- Fetch specific branches: `git fetch origin <branch-name>`
- On network failures, retry up to 4 times with exponential backoff (2s, 4s, 8s, 16s)

### Commits

- Use conventional commit style where appropriate (e.g., `feat:`, `fix:`, `docs:`, `chore:`)
- Keep commits atomic — one logical change per commit
- Do not commit secrets, credentials, or `.env` files

## Coding Conventions

These conventions should be followed as the codebase develops:

- **Simplicity over cleverness** — write clear, readable code
- **No over-engineering** — only build what is needed now
- **Security first** — validate at system boundaries, avoid OWASP top 10 vulnerabilities
- **Tests required** — new functionality should include tests
- **No dead code** — remove unused imports, variables, and functions rather than commenting them out

## Testing

No test framework is configured yet. When one is added, document:

- How to run the full test suite
- How to run a single test
- Test file naming conventions
- Coverage requirements

## Build & Run

- **Install dependencies**: `pip install -r requirements.txt`
- **Run locally**: `python app.py` (starts Flask dev server on http://localhost:5000)
- **Production**: Use a WSGI server like gunicorn: `gunicorn app:app`

## Key Decisions Log

Track important architectural and tooling decisions here as they are made:

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-01-30 | Repository initialized | Bootstrapping AgentOS project |
| 2026-03-31 | Flask + Jinja2 web UI | Simple stack, no build step, fast iteration |

## Updating This File

Keep `CLAUDE.md` current as the project evolves. When adding new modules, changing tooling, or establishing new conventions, update the relevant sections. This file is the primary onboarding reference for both AI assistants and human contributors.
