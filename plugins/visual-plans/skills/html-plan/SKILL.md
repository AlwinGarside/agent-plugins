---
name: html-plan
description: Present the plan as a visual HTML document. Expects the announced ‹PATH› and the original Markdown plan as arguments.
license: MIT
arguments: [announced_path, markdown_plan]
argument-hint: [announced_path] [markdown_plan]
allowed-tools: Read(${CLAUDE_SKILL_DIR}/assets/scaffold.html *) Read(${CLAUDE_SKILL_DIR}/references/REFERENCE.md *) Bash(${CLAUDE_SKILL_DIR}/scripts/present_plan.sh $announced_path *)
---

# HTML Plan

## Available scripts

- **`scripts/present_plan.sh`** — Presents an ‘HTML plan’ to the user.
  
  ```
  Usage: $0 [options] PATH HTML
  
  Present an HTML plan to the user.
  
  Options:
    -h, --help    Show this help message and exit.
  
  Arguments:
    PATH    Previously announced path.
    HTML    The plan content as an HTML string.
  ```

> [!NOTE]
> All script paths are relative to the skill directory root as per the Agent Skills specification.

## Workflow
 
1. Read [`assets/scaffold.html`](assets/scaffold.html) for the full HTML scaffold.  
   Read [`references/REFERENCE.md`](references/REFERENCE.md) for the diagram patterns and styling guidance.
  
2. Present a self-contained HTML version of the plan to the user using `scripts/present_plan.sh ‹PATH› ‹HTML›` directly. Don't write the ‘HTML plan’ to a temporary file.
   
   > [!IMPORTANT]
   > In Codex, run `scripts/present_plan.sh` with `sandbox_permissions: "require_escalated"`. Provide a concise justification that the script must open the visual plan in the user's browser. If Codex cannot obtain this permission, stop and tell the user; do not try another application or command.
