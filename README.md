# Kaivoryn

A learning project building a full-stack web platform from infrastructure up,
exploring modern backend, frontend, and DevOps practices.

## Status

In early development. Currently building out the backend API.

## Structure

```bash
.
└── kaivoryn
    ├── api
    │   ├── pyproject.toml
    │   ├── .python-version
    │   ├── README.md
    │   ├── src
    │   ├── uv.lock
    │   └── .venv
    ├── .env.example
    ├── .git
    └── .gitignore
```

## Getting started

Each service has its own README with setup instructions.
See [`api/README.md`](./api/README.md) for the backend.

## Conventions

- Secrets live in `.env` files (gitignored).
  `.env.example` documents required variables.
- Git commit messages follow [Conventional Commits](https://www.conventionalcommits.org/).