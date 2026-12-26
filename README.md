# Alwin Garside's Coding Agent Plugins

This marketplace offers three plugins for Codex and Claude Code.

- [Skill Creation](#agent-skills) helps you test when an agent uses a skill and how well the skill works.
- [GitHub Utils](#github-utils) helps you push changes and address pull request feedback.
- [Software Design](#software-design) helps agents spot design problems in code.

## Installation

Add the marketplace once, then install each plugin you want.

### Codex

```bash
codex plugin marketplace add AlwinGarside/agent-plugins
```

### Claude Code

```bash
claude plugin marketplace add AlwinGarside/agent-plugins
```

## Plugins and skills

### Agent Skills

```bash
codex plugin add alg-agent-skills@AlwinGarside
claude plugin install alg-agent-skills@AlwinGarside
```

- [`alg-agent-skills:optimize-skill-description`](plugins/alg-agent-skills/skills/optimize-skill-descriptions/SKILL.md) tests which prompts trigger a skill and refines its description so the agent uses it for the right tasks.
- [`alg-agent-skills:evaluate-skill-output-quality`](plugins/alg-agent-skills/skills/evaluate-skill-output-quality/SKILL.md) compares results on the same tasks with and without the skill. It checks the results against expected outcomes and uses failures to guide improvements.

### GitHub Utils

```bash
codex plugin add alg-github@AlwinGarside
claude plugin install alg-github@AlwinGarside
```

Both skills push the current branch, create a draft pull request if needed, and fix failing required checks. Run them on a branch other than `main` with `jq` installed and the GitHub CLI (`gh`) signed in.

- [`alg-github:babysit-github-pr`](plugins/alg-github/skills/babysit-github-pr/SKILL.md) starts from committed changes. It addresses review feedback and monitors the pull request until all feedback is resolved and the pull request is ready to merge.
- [`alg-github:push-to-github-and-babysit-copilot`](plugins/alg-github/skills/push-to-github-and-babysit-copilot/SKILL.md) commits staged changes before pushing. It requests a fresh Copilot review when needed and addresses actionable feedback from Copilot.

### Software Design

```bash
codex plugin add alg-software-design@AlwinGarside
claude plugin install alg-software-design@AlwinGarside
```

- [`alg-software-design:always-use-this-naming-skill-when-choosing-a-name-in-code`](plugins/alg-software-design/skills/always-use-this-naming-skill-when-choosing-a-name-in-code/SKILL.md) helps you choose names that tell readers what a variable holds or what a method does.
- [`alg-software-design:red-flag-hard-to-pick-name`](plugins/alg-software-design/skills/red-flag-hard-to-pick-name/SKILL.md) checks whether a design problem makes something hard to name. For example, a function that both validates and saves an order might be clearer as two functions.
- [`alg-software-design:red-flag-vague-name`](plugins/alg-software-design/skills/red-flag-vague-name/SKILL.md) flags names that could mean several things and suggests more specific ones, such as `retryCount` in place of `count`.
