---
name: babysit-github-pr
description: Monitor a GitHub PR for feedback until it has enough approvals and all outstanding feedback is resolved.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/check-for-feedback.sh *) Bash(${CLAUDE_SKILL_DIR}/scripts/pr-comment.sh *) Bash(${CLAUDE_SKILL_DIR}/scripts/wait-for-pr-checks.sh *)
---

# Babysit a GitHub PR

## Available scripts

These paths are relative from the skill directory root, as per the Agent Skills Specification.

- `scripts/check-for-feedback.sh` — Wait for Copilot to finish reviewing the PR.
- `scripts/pr-comment.sh` — Reply to, and optionally resolve, a single PR review thread.
  
      Usage: scripts/pr-comment.sh [options] THREAD_ID REPLY_BODY
  
      Post ‹REPLY_BODY› to the review thread identified by ‹THREAD_ID›.
      
      Options:
        -h, --help    Show this help message and exit.
        --resolve     Resolve the thread after posting the comment.
      
      Arguments:
        THREAD_ID    Thread ID of the GitHub PR review thread to reply to.
        REPLY_BODY   The body of the reply comment to post to the thread.
  Usage: scripts/pr-comment.sh [options] THREAD_ID REPLY_BODY
      
      Post REPLY_BODY to one review thread.
      
      If URL is provided, the HTML plan will be presented to the user from the URL.
      If PATH and HTML are provided, the provided HTML plan will be presented to the user from PATH.
      
      Options:
        -h, --help    Show this help message and exit.
        --resolve     Resolve the thread after posting the comment.
      
      Arguments:
        THREAD_ID    Thread ID of the GitHub PR review thread to reply to.
        REPLY_BODY   The body of the reply comment to post to the thread.
  
- `scripts/wait-for-pr-checks.sh` — Wait for required PR checks to pass.
  
      Usage: scripts/wait-for-pr-checks.sh
      
      Wait until all required pull request checks are finished and report the results.
      
      Uses `gh` to retrieve the list of PR checks for the current branch, and then keeps polling until they’re done.
      In the case of a failure, the results are printed to stdout.
      
      Options:
        -h, --help    Show this help message and exit.
      
      Exit codes:
        0  Success — all required PR checks are passing.
        1  Failure — stdout is a JSON array of failed/cancelled required checks.
        3  Timeout.
        4  AUTH or API failure.

## Comment instructions

When replying to PR review threads or comments,

- use `scripts/pr-comment.sh`;
- use GitHub Flavored Markdown;
- match the language of the comment you’re replying to;
- use casual language without jargon:
  - use plain, natural language that is immediately understandable — never sacrifice clarity for brevity;
  - use concrete wording instead of compressed or needlessly abstract language;
  - avoid mannered prose;
- provide context for the commenter:
  - assume reviewers are willing to learn — it is possible that the reviewer knows little about the subject or certain development methodologies, so you may need to explain those fully;
  - avoid using jargon whenever possible — when jargon is used, a brief explanation should be given within the comment;
  - aim for a balance between comprehensibility and detail so that reviewers can gain information from your comment;
- always reply to PR issue comments in a new issue comment;
- use quote replies when replying to PR issue comments, multiple PR review comments in a PR review thread at once, or long PR review comments that cover multiple topics;
- resolve threads if you have given the commenter what they requested; otherwise, ask them to resolve the thread if they are satisfied.

## Workflow

1. Check the git status
   
   - If this is not a GitHub repo, stop and inform the user.
   - If the branch is `main`, stop and suggest creating a task branch.
   - If there are uncommitted changes, excluding untracked files, stop and suggest committing the changes first.
   - Identify a JIRA issue from the branch name or task context when possible.

2. Push and wait for required PR checks
   
   - Push the current branch.
   - If no PR exists, create a draft PR.
   - Run `scripts/wait-for-pr-checks.sh`. While waiting for it to finish, don’t provide commentary updates if there is nothing new to report.
     - Exit `0`: continue to ‘3. Check for feedback’.
     - Exit `1`: stdout is a JSON array of failed/canceled required checks; fix them, commit the fix(es), then restart from ‘2. Push and wait for required PR checks’.
     - Exit `3`: timeout. Stop and report the timeout.
     - Exit `4`: GitHub/API/auth failure.
       - Investigate the failure;
       - if a fix is possible, implement a fix for the failure, then restart from ‘2. Push and wait for required PR checks’,
       - otherwise, stop and report the failure.

3. Check for feedback
   
   - If the PR is still a draft PR, make it a ready PR.
   - Run `scripts/check-for-feedback.sh`,
     - Exit `0`: There are no unresolved PR review threads; skip to ‘5. Evaluate’.
     - Exit `1`: `stdout` is a JSON array of unresolved PR review threads and comments; continue to ‘4. Address feedback’.
     - Exit `3`: Stop and report timeout or GitHub/API/auth failure.

4. Address feedback
   
   Supervise the evaluation and implementation of all feedback threads, each in a separate subagent.
   
   For each thread, spawn a fork of the current context in a subtask agent. Make sure the subagent preserves the full context, and doesn’t retrigger any session-start skills. Give the subagent these instructions:
   
     - Objectively evaluate the feedback thread. Consider whether it’s valid, worthwhile, actionable, and in-scope.
       - Be skeptical of feedback that is fully contrary to the intent of commits.
       - Ignore feedback from agents such as `@copilot`, `@codex` or `@claude` about style or formatting, especially if the file in question is not dictated to follow any style spec.
       - Check whether you or the user haven’t already replied to the feedback and are awaiting a response.
     - If the feedback passes evaluation,
       - implement a fix;
       - commit the changes as a separate commit, but do not push yet;
       - write a custom reply to the thread.
     - If the feedback is invalid, unclear or ambiguous, or the feedback seems valid, but you are unsure how to implement it, write a reply to the thread.
   
   Once all subagents are done,
   
    1. check if there are any unanswered PR issue comments and attend to those;
    2. restart from ‘2. Push and wait for required PR checks’.

5. Evaluate
   
   Check the PR state;
   
   - if the PR is ‘Ready to Merge’, you’re done; continue to ‘6. Done’,
   - otherwise, wait a reasonable amount and restart from ‘3. Check for feedback’.
   
   > [!NOTE]
   > This skill has no timeout, the idea is to keep checking for feedback until all feedback is resolved _and_ the PR is “Ready to Merge”.

6. Done
   
   Present the user with an overview of the feedback, if any, and how each was addressed.
