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
       └─╴alg-github/                  ← GitHub utils plugin

## Coding Style & Naming Conventions

Follow the Google Shell Style Guidelines.

## Testing Guidelines

No automated test framework or coverage threshold is configured. Every shell change should pass `bash -n` and ShellCheck. Exercise altered exit paths and GitHub API responses manually, including failure and timeout cases. Validate manifests after every metadata or version change.

## Commit & Pull Request Guidelines

Use Conventional Commit prefixes.

## Release & Security Notes

Keep the Codex and Claude plugin versions synchronized.

## Agent skills

### Issue tracker

issues live in the repo's GitHub Issues. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the default triage labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Multi-context: a root `GLOSSARY-MAP.md` pointing to per-context `GLOSSARY.md` files. See `docs/agents/domain.md`.
