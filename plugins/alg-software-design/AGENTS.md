# Plugin Guidelines

## Plugin Structure & Module Organization

    plugins/alg-software-design/
    ├─╴.claude-plugin/
    │  └─╴plugin.json                       ← plugin manifest for Claude
    ├─╴skills/                              ← contains skills in the format defined by the Agent Skills spec
    │  ├─╴‹skill-name›/
    │  │  ├─╴SKILL.md                       ← metadata + instructions
    │  │  ├─╴scripts/                       ← optional: executable code
    │  │  ├─╴references/                    ← optional: documentation
    │  │  ├─╴assets/                        ← optional: templates, resources
    │  │  └─╴evals/
    │  │     ├─╴evals.json                  ← skill evaluation test cases
    │  │     ├─╴train_queries.json          ← queries used to identify failures and guide improvements of skill description 
    │  │     └─╴validation_queries.json     ← queries used to check whether skill description improvements generalize
    │  └─╴‹skill-name›-workspace/           ← workspace used for skill evaluation (ignored by git)
    │     └─╴iteration-‹N›/
    │        ├─╴eval-‹test-case›/
    │        │  ├─╴with_skill/
    │        │  │  ├─╴outputs/              ← files produced by the run
    │        │  │  ├─╴timing.json           ← tokens and duration
    │        │  │  └─╴grading.json          ← assertion results
    │        │  └─╴with_skill/
    │        │     ├─╴outputs/
    │        │     ├─╴timing.json
    │        │     └─╴grading.json
    │        └─╴benchmark.json              ← aggregated statistics
    └─╴plugin.json                          ← plugin manifest
