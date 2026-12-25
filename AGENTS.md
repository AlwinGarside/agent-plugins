# Repository Guidelines

This repository publishes agent plugins as defined in the Agent Plugins spec.

## Project Structure & Module Organization

    /
    ├─╴.agents/
    │  └─╴plugins/
    │     └─╴marketplace.json          ← marketplace manifest
    ├─╴.claude-plugin/
    │  └─╴marketplace.json             ← marketplace manifest for Claude
    ├─╴docs/
    │  └─╴agents/                      ← agent documentation
    └─╴plugins/                        ← contains agent plugins  
       ├─╴alg-agent-skills/            ← Agent Skills plugin
       ├─╴alg-github/                  ← GitHub plugin
       └─╴alg-software-design/         ← Software Design Philosophy plugin

## Coding Style & Naming Conventions

For shell code, follow the Google Shell Style Guidelines.

## Commit & Pull Request Guidelines

For commit messages, follow the [commit instructions](docs/agents/commit-instructions.md).  
For pull requests, follow the [PR instructions](docs/agents/pr-instructions.md).

Keep the Codex and Claude plugin versions synchronized.

## Agent skills

### Issue tracker

Issues live in the repo's GitHub Issues. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the default triage labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Multi-context: a root `GLOSSARY-MAP.md` pointing to per-context `GLOSSARY.md` files. See `docs/agents/domain.md`.
