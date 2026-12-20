# Issue tracker: GitHub

Issues and specs for this repo live as GitHub issues.

## Conventions

- **Create an issue**: Create a GitHub issue.
- **Read an issue**: Fetch a GitHub issue and its comments.
- **List issues**: Search GitHub issues with the appropriate label and state.
- **Make an issue a sub-issue of a parent**: Create a GitHub sub-issue, or add an existing GitHub issue as a sub-issue afterward.
- **Blocking**: GitHub's **native issue dependencies**, the canonical, UI-visible representation. Mark an issue as blocked by another issue. A ticket is unblocked when every blocker is closed.
- **Count open blockers**: Count a GitHub issue's native issue dependencies.
- **Comment on an issue**: Add a comment to a GitHub issue.
- **Apply / remove labels**: Apply / dismiss labels on a GitHub issue.
- **Close**: Post the explanation in a GitHub issue comment, then close the issue.

Infer the repo from `git remote -v`.

## Pull requests as a triage surface

**PRs as a request surface: no.**

## When a skill says "publish to the issue tracker"

Create a GitHub issue.

## When a skill says "fetch the relevant ticket"

Read it as in **Read an issue** above.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a single issue with **child** issues as tickets.

- **Map**: a single issue labelled `wayfinder:map`, holding the Notes / Decisions-so-far / Fog body.
- **Child ticket**: an issue linked to the map as a GitHub sub-issue (see **Make an issue a sub-issue of a parent**). Labels: `wayfinder:<type>` (`research`/`prototype`/`grilling`/`task`). Once claimed, the ticket is assigned to the driving dev.
- **Blocking**: see **Blocking** under Conventions.
- **Frontier query**: list the map's open children, drop any with an open blocker (see **Count open blockers**) or an assignee; first in map order wins.
- **Claim**: Assign the issue to the driving dev at the session's first write.
- **Resolve**: Post the answer as an issue comment, then close the issue, then append a context pointer (gist + link) to the map's Decisions-so-far.
