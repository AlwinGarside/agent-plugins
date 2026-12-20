# Pull request instructions

Use this template for writing the PR body:

```markdown
## Summary

‹diagram, diff-sketch, or tree›

## Evidence

- **Before:** ‹screenshot/output/failing test run›
  **After:** ‹screenshot/output/passing test run›

## Merge Danger

**Door:** ‹one-way or two-way›

‹optional: description›

**Blast Radius:** ‹one-word description›

‹optional: potential ramifications of merge›
```

Write in plain, simple language:

  - use familiar words, concrete examples, and precise verbs;
  - use language that is immediately understandable — never sacrifice clarity for brevity;
  - use consistent vocabulary — do not introduce synonyms or alternative wording merely for variety, elegance, or to avoid repetition;
  - clarity and consistency must take precedence over stylistic polish.

Use the domain language from `GLOSSARY.md`.

Try to determine whether the task at hand is associated with an issue. If so,

  - include the issue identifier near- or at the start of the title;
  - include a link to the issue at the end of the summary, e.g.:
    
    > Story: #123 Implement something awesome

## Sections

### Summary

Explain causes before consequences and make sure your logical sequence is clear and sound. Help build an intuition of how things interact, because this may not always be obvious to reviewers.

Pick the smallest view that makes the key point clear.

To show logic or an algorithm as pseudocode:

```text
on(save)
  if content is unchanged
    return cached result
  write new content
  return fresh result
```

To show runtime control flow as a call tree:

```text
submitForm
  createSession
    persistPrompt
    launchAgent
  navigateToSession
```

To show UI structure as a component tree, including state and module boundaries that matter:

 ```text
 <SessionPage> (apps/example/src/routes/session.tsx)
   useSessionEvents()
   <SessionToolbar>
     <RunSkillButton> (packages/ui)
 ```

To show file responsibility or a broad refactor as a shallow file tree:

```text
src/
├── commands/       # parses user actions
├── sessions/       # owns session state
└── transport/      # sends API requests
```

To show component interaction, control flow, or data flow with Mermaid:

```mermaid
sequenceDiagram
    participant User
    participant UI
    participant Daemon
    User->>UI: choose command
    UI->>Daemon: send expanded prompt
    Daemon-->>UI: stream result
```

Use `diff` when the point is what changes and the surrounding shape already exists. Match the diff shape to the topic.

For a component change:

```diff
 <SessionPage>
   useSessionEvents()
   <SessionToolbar>
+    <RunSkillButton />
   <SessionTimeline>
+    <SkillResultCard />
```
  
For a file-layout change:

```diff
 src/
 ├── commands/
+│   └── show-me.ts       # expands the slash command
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```
  
For a call-tree or call-stack change:

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
-  navigateToSession
+  navigateToSession
+    subscribeToEvents
```

For a state or control-flow change:

```diff
 on(save)
-  write content
+  if content is unchanged
+    return cached result
+  write new content
+  invalidate cache
```

To show the whole block when most of it is new, when omitted context would hide ownership or order, or when the user needs a copyable target shape:

```php
function expand_skill(string $command): string
{
    $skillName = substr($command, 1);

    return "use the {$skillName}";
}
```

#### Guidance

Place each visual next to the short text it supports.

You may use one of these, you may use several, it is unlikely you will use all of them. Use your judgement and don’t overwhelm the reader.

### Evidence

Concrete evidence that the change works. Show a before and after.

Screenshots are S-tier — when the environment is set up for it and the change is visual.

Execution-based evidence is A-tier. Test results, console output. Show the exact test that now fails and passes, using pseudocode.

### Merge Danger

Describe whether it’s a one-way or two-way door. You can walk back through two-way doors, but not one-way doors. A PR that is cheap to roll back is lower risk. Changes that involve destructive actions or hard-to-reverse decisions are one-way doors.

The blast radius is the potential impact or scope of the changes introduced by this PR. Consider all possibilities. Examples are layout shift, breakages for consumers, mobile responsiveness, etc.

### Attribution

Determine the effective Coding Agent runtime model identifier and reasoning effort. Use the current thread’s runtime metadata or its rollout’s `turn_context`; not defaults, model-picker selections, or UI labels. Never guess or substitute a different model or reasoning effort.

For example:

>
> ---
>
> 🤖 Generated with [Codex](https://openai.com/codex/) _([GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) • medium, xhigh)_

## PR comments

- Follow the Conventional Comments standard.
- When responding to feedback, lead with your stance on the recipient’s input.
- Add an attribution to the end of PR comments using this format:
  
  ```markdown
  _— [‹agent›](‹agent-url›) ([‹model›](‹model-url›) • ‹reasoning-effort›)_
  ```
  
  For example:
  
  > _— [Claude Code](https://claude.com/claude-code) ([Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5) • high)_
