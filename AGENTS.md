# Repository Guidelines

This repository publishes agent plugins as defined in the Agent Plugins spec.

## Project Structure & Module Organization

    /
    ├─╴.agents/
    │  └─╴plugins/
    │     └─╴marketplace.json       ← marketplace manifest
    ├─╴.claude-plugin/
    │  └─╴marketplace.json          ← marketplace manifest for Claude
    ├─╴docs/
    │  └─╴agents/                   ← agent documentation
    └─╴plugins/  
       └─╴alg-‹plugin-name›/        ← plugin structure as defind in the Agent Plugins specification
          ├─╴.claude-plugin/
          │  └─╴plugin.json                 ← plugin manifest for Claude
          ├─╴skills/
          │  ├─╴‹skill-name›/               ← skill structure as defined in the Agent Skills specification
          │  │  ├─╴SKILL.md                         ← metadata + instructions
          │  │  ├─╴scripts/                         ← optional: executable code
          │  │  ├─╴references/                      ← optional: documentation
          │  │  ├─╴assets/                          ← optional: templates, resources
          │  │  └─╴evals/
          │  │     ├─╴evals.json                    ← skill evaluation test cases
          │  │     ├─╴train_queries.json            ← trigger eval queries training set 
          │  │     └─╴validation_queries.json       ← trigger eval queries validation set
          │  └─╴‹skill-name›-workspace/     ← workspace used for skill evaluation (ignored by git)
          │     └─╴iteration-‹N›/
          │        ├─╴eval-‹test-case›/
          │        │  ├─╴with_skill/
          │        │  │  ├─╴outputs/                ← files produced by the run
          │        │  │  ├─╴timing.json             ← tokens and duration
          │        │  │  └─╴grading.json            ← assertion results
          │        │  └─╴with_skill/
          │        │     ├─╴outputs/
          │        │     ├─╴timing.json
          │        │     └─╴grading.json
          │        └─╴benchmark.json                ← aggregated statistics
          └─╴plugin.json                    ← plugin manifest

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
