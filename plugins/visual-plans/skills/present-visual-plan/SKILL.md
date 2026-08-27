---
name: present-visual-plan
description: Present a visual version of every plan. Invoke immediately before finalizing any new, revised, or replacement plan.
user-invocable: false
license: MIT
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/announce_plan.sh *)
---

# Present Visual Plan

## Available scripts

- **`scripts/announce_plan.sh`** — Announces an ‘HTML plan’. 
  
  ```
  Usage: scripts/announce_plan.sh [PATH | URL]
  
  Announce an HTML plan to the user.
  If no PATH or URL is provided, a placeholder is created and its path returned.
  
  Options:
    -h, --help    Show this help message and exit.
  
  Arguments:
    PATH    Path that the plan will be published to.
    URL     URL that the plan will be published to.
  ```
  
> [!IMPORTANT]
> In Codex, run `scripts/announce_plan.sh` with `sandbox_permissions: "require_escalated"`. Provide a concise justification that the script must open the placeholder plan in the user's browser. If Codex cannot obtain this permission, stop and tell the user; do not try another application or command.

## Workflow

1. Announce the ‘HTML plan’:
   
   ```bash
   scripts/announce_plan.sh
   ```
   
   The script will return the ‹PATH› to the ‘HTML plan’.

2. As the last step before you finalize a plan, and before you present it to the user for approval, spawn a fork of the current context in a subtask agent and instruct it to use the `html-plan` skill. Provide the ‹PATH› returned earlier and the full plan you intend to present to the user, verbatim. Don't write the plan to a temporary file.
   
   Then finalize the regular Markdown plan and present it to the user while the subagent presents the visual ‘HTML plan’ in the background. The subagent is a fire-and-forget subtask and will not provide you with any additional relevant information.
   
   If it is not possible to spawn the subagent as a fork of the current context, notify the user and continue as normal.
