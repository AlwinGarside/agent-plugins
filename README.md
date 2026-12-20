# Alwin Garside's Coding Agent Plugins

## Instalation

```bash
codex plugin marketplace add AlwinGarside/agent-plugins
```

or

```bash
claude plugin marketplace add AlwinGarside/agent-plugins
```

## Plugins

### Github Utils

```
codex plugin add alg-github@AlwinGarside
```

or

```
claude plugin install alg-github@AlwinGarside
```


#### [Babysit a GitHub PR](plugins/alg-github/skills/babysit-github-pr/SKILL.md)

```
alg-github:babysit-github-pr
```

Monitor a GitHub PR for feedback until it has enough approvals and all outstanding feedback is resolved.

#### [Push to GitHub and babysit `@copilot`](plugins/alg-github/skills/push-to-github-and-babysit-copilot/SKILL.md)

```
alg-github:push-to-github-and-babysit-copilot
```

Push changes to a GitHub repo, ensure a PR exists and monitor it for feedback from `@copilot`.
