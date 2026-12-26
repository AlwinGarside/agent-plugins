---
name: optimize-skill-name
description: Use to improve a skill’s name so it triggers reliably on relevant prompts.

metadata:
  credits:
    url: https://agentskills.io/skill-creation/optimizing-descriptions
---

# Optimize skill name

Systematically test and improve a skill’s name for triggering accuracy.

A skill only helps if it gets activated. In Codex, the default list includes only names and locations, so the `name` field in a `SKILL.md` frontmatter is the primary mechanism Codex uses to decide whether to load a skill for a given task. An under-specified name means the skill won’t trigger when it should; an over-broad name means it triggers when it shouldn’t.

If the task appears only in a skill’s description, give it a name that describes the task. For example, if `release` writes release notes, rename it `write-release-notes`.

## How skill triggering works

Agents use progressive disclosure to manage context. At startup, Codex loads only the `name` and location of each available skill — just enough to decide when a skill might be relevant. When a user’s task matches a name, the agent reads the full `SKILL.md` into context and follows its instructions.

This means the name carries the entire burden of triggering. If the name doesn’t convey when the skill is useful, Codex won’t know to reach for it.

One important nuance: agents typically only consult skills for tasks that require knowledge or capabilities beyond what they can handle alone. A simple, one-step request like “read this PDF” may not trigger a PDF skill even if the name matches perfectly, because the agent can handle it with basic tools. Tasks that involve specialized knowledge – an unfamiliar API, a domain-specific workflow, or an uncommon format – are where a well-written name can make the difference.

## Writing effective names

Before testing, it helps to know what a good name looks like. A few principles:

- **Use imperative phrasing.** Frame the name as an instruction to the agent: `write-release-notes` rather than `release`. The agent is deciding whether to act, so tell it when to act.
- **Focus on user intent, not implementation.** Describe what the user is trying to achieve, not the skill’s internal mechanics. The agent matches against what the user asked for.
- **Err on the side of being pushy.** Explicitly list contexts where the skill applies, including cases where the user doesn’t name the domain directly: “even if they don’t explicitly mention ‘CSV’ or ‘analysis.’”
- **Keep it concise.** A few words to a short sentence is usually right — long enough to cover the skill’s scope, short enough that it doesn’t bloat the agent’s context across many skills. The Agent Skills specification enforces a hard limit of 64 characters.

## Designing trigger eval queries

To test triggering, you need a set of eval queries — realistic user prompts labeled with whether they should or shouldn’t trigger the skill.

```json
[
  { "query": "I've got a spreadsheet in ~/data/q4_results.xlsx with revenue in col C and expenses in col D — can you add a profit margin column and highlight anything under 10%?", "should_trigger": true },
  { "query": "whats the quickest way to convert this json file to yaml", "should_trigger": false }
]
```

Aim for about 20 queries: 8-10 that should trigger and 8-10 that shouldn’t.

### Should-trigger queries

These test whether the name captures the skill’s scope. Vary them along several axes:

- **Phrasing**: some formal, some casual, some with typos or abbreviations.
- **Explicitness**: some name the skill’s domain directly (“analyze this CSV”), others describe the need without naming it (“my boss wants a chart from this data file”).
- **Detail**: mix terse prompts with context-heavy ones — a short “analyze my sales CSV and make a chart” alongside a longer message with file paths, column names, and backstory.
- **Complexity**: vary the number of steps and decision points. Include single-step tasks alongside multistep workflows to test whether the agent can discern the skill is relevant when the task it addresses is buried in a larger chain.

The most useful should-trigger queries are ones where the skill would help but the connection isn’t obvious from the query alone. These are the cases where name wording makes the difference — if the query already asks for exactly what the skill does, any reasonable name would trigger.

### Should-not-trigger queries

The most valuable negative test cases are **near-misses** — queries that share keywords or concepts with the skill but actually need something different. These test whether the name is precise, not just broad.

For a CSV analysis skill, weak negative examples would be:

- `"Write a fibonacci function"` — obviously irrelevant, tests nothing.
- `"What's the weather today?"` — no keyword overlap, too easy.

Strong negative examples:

- `"I need to update the formulas in my Excel budget spreadsheet"` — shares “spreadsheet” and “data” concepts, but needs Excel editing, not CSV analysis.
- `"can you write a python script that reads a csv and uploads each row to our postgres database"` — involves CSV, but the task is database ETL, not analysis.

### Tips for realism

Real user prompts contain context that generic test queries lack. Include:

- File paths (`~/Downloads/report_final_v2.xlsx`)
- Personal context (`"my manager asked me to..."`)
- Specific details (column names, company names, data values)
- Casual language, abbreviations, and occasional typos

## Testing whether a name triggers

The basic approach: run each query through an agent with the skill installed and observe whether the agent invokes it. Make sure the skill is registered and discoverable by an agent — how this works varies by client (e.g., a skills directory, a configuration file, or a CLI flag).

Most agent clients provide some form of observability — execution logs, tool call histories, or verbose output — that lets you see which skills were consulted during a run. Check the client’s documentation for details. The skill triggered if the agent loaded your skill’s `SKILL.md`; it didn’t trigger if the agent proceeded without consulting it.

A query “passes” if:

- `should_trigger` is `true` and the skill was invoked, or
- `should_trigger` is `false` and the skill was not invoked.

### Running multiple times

Model behavior is nondeterministic — the same query might trigger the skill on one run but not the next. Run each query multiple times (3 is a reasonable starting point) and compute a **trigger rate**: the fraction of runs where the skill was invoked.

A should-trigger query passes if its trigger rate is above a threshold (0.5 is a reasonable default). A should-not-trigger query passes if its trigger rate is below that threshold.

With 20 queries at 3 runs each, that’s 60 invocations. Run this example from a project where Codex can discover the skill. Set `SKILL_NAME` to the name in the skill’s front matter, without the plugin prefix. The check counts reads that print the `name: my-skill` line. It misses partial reads that skip the front matter.

```bash
#!/bin/bash
QUERIES_FILE="${1:?Usage: $0 <queries.json>}"
SKILL_NAME="my-skill"
RUNS=3

# Codex emits one JSON event per line. Check the whole run for a command
# that returned the target skill's name from SKILL.md.
check_triggered() {
  local query="$1"

  codex exec \
    --web-search disabled \
    --no-read-memories \
    --no-subagents \
    --effort low \
    --sandbox read-only \
    --skip-git-repo-check \
    --ephemeral \
    --ignore-user-config \
    --json \
    "$query" </dev/null 2>/dev/null \
    | jq --slurp --exit-status --arg skill "$SKILL_NAME" '
        any(.[];
          .type == "item.completed" and
          .item.type == "command_execution" and
          ((.item.command // "") | contains("SKILL.md")) and
          any((.item.aggregated_output // "") | split("\n")[];
            rtrimstr("\r") == "name: \($skill)")
        )
      ' >/dev/null
}

count=$(jq length "$QUERIES_FILE")
for i in $(seq 0 $((count - 1))); do
  query=$(jq --raw-output ".[$i].query" "$QUERIES_FILE")
  should_trigger=$(jq --raw-output ".[$i].should_trigger" "$QUERIES_FILE")
  triggers=0

  for ((run = 0; run < RUNS; run++)); do
    check_triggered "$query" && triggers=$((triggers + 1))
  done

  jq --null-input \
    --arg query "$query" \
    --argjson should_trigger "$should_trigger" \
    --argjson triggers "$triggers" \
    --argjson runs "$RUNS" \
    '{query: $query, should_trigger: $should_trigger, triggers: $triggers, runs: $runs, trigger_rate: ($triggers / $runs)}'
done | jq --slurp '.'
```

> [!TIP]
>
> If your agent client supports it, you can stop a run early once the outcome is clear — the agent either consulted the skill or started working without it. This can significantly reduce the time and cost of running the full eval set.

## Avoiding overfitting with train/validation splits

If you optimize the name against all your queries, you risk overfitting — crafting a name that works for these specific phrasings but fails on new ones.

The solution is to split your query set:

- **Train set (\~60%)**: the queries you use to identify failures and guide improvements.
- **Validation set (\~40%)**: queries you set aside and only use to check whether improvements generalize.

Make sure both sets contain a proportional mix of should-trigger and should-not-trigger queries — don’t accidentally put all the positives in one set. Shuffle randomly and keep the split fixed across iterations so you’re comparing apples to apples.

If you’re using a script like the one [above](#running-multiple-times), you can split your queries into two files — `train_queries.json` and `validation_queries.json` — and run the script against each one separately.

## The optimization loop

1. **Evaluate** the current name on both _train and validation sets_. The train results guide your changes; the validation results tell you whether those changes are generalizing.
2. **Identify failures** in the _train set_: which should-trigger queries didn’t trigger? Which should-not-trigger queries did?
   - Only use train set failures to guide your changes — keep validation set results out of the process.
3. **Revise the name.** Focus on generalizing:
   - If should-trigger queries are failing, the name may be too narrow. Broaden the scope or add context about when the skill is useful.
   - If should-not-trigger queries are false-triggering, the name may be too broad. Add specificity about what the skill does _not_ do, or clarify the boundary between this skill and adjacent capabilities.
   - Avoid adding specific keywords from failed queries — that’s overfitting. Instead, find the general category or concept those queries represent and address that.
   - If you’re stuck after several iterations, try a structurally different approach to the name rather than incremental tweaks. A different framing or sentence structure may break through where refinement can’t.
   - Check that the name stays under the 64-character limit — names tend to grow during optimization.
4. **Repeat** steps 1-3 until all _train set_ queries pass, or you stop seeing meaningful improvement.
5. **Select the best iteration** by its validation pass rate — the fraction of queries in the _validation set_ that passed. Note that the best name may not be the last one you produced; an earlier iteration might have a higher validation pass rate than later ones that overfit to the train set.

Five iterations is usually enough. If performance isn’t improving, the issue may be with the queries (too easy, too hard, or poorly labeled) rather than the name.

## Applying the result

Once you’ve selected the best name:

1. Update the `name` field in the `SKILL.md` frontmatter, rename the skill directory to match, and update references to the old name.
2. Verify the name is under the 64-character limit.
3. Verify the name triggers as expected. Try a few prompts manually as a quick sanity check. For a more rigorous test, write 5-10 fresh queries (a mix of should-trigger and should-not-trigger) and run them through the eval script — since these queries were never part of the optimization process, they give you an honest check on whether the name generalizes.

Before and after:

```yaml theme={null}
# Before
name: process-csv-files.

# After
name: analyze-csv-tsv-excel-data-files
```

The improved name is more specific about what the skill does.
