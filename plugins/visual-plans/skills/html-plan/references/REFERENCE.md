# HTML Plan

The ‘HTML plan’ is rendered as a single self-contained HTML file. Tailwind and Mermaid both come from CDNs. Mermaid handles graph-shaped diagrams reliably; hand-built divs and inline SVG handle the more editorial visuals (mass diagrams, cross-sections). Mix the two — don't lean on Mermaid for everything, it'll start to look generic.

> [!NOTE]
> The guidance below only applies to the ‘HTML Plan’, not the regular (Markdown) plan. 

Use [`assets/scaffold.html`](../assets/scaffold.html) as scaffold for the ‘HTML plan’.

## Header

Repo name, date, and a compact legend: solid box = module, dashed line = seam, red arrow = leakage, thick dark box = deep module.

## Summary

Describe what is changing and why.

## Implementation step card

The diagrams carry the weight. Prose is sparse, plain, and uses the glossary terms (from the `/codebase-design` skill) without ceremony.

Each step is one `<article>`:

- **Title** — short, names the change (e.g. "Collapse the Order intake pipeline").
- **Badge row** — impact (`High` = crimson, `Medium` = amber, `Low` = slate).
- **Files** — monospaced list, `font-mono text-sm`.
- **Before / After diagram** — the centerpiece. Two columns, side by side. See ‘Diagram patterns’ below.
- **Problem** — one sentence. What hurts.
- **Solution** — one sentence. What changes.
- **Changes** — bullets, ≤6 words each. e.g. "Tests hit one interface", "Pricing logic stops leaking", "Delete 4 shallow wrappers".
- **ADR callout** (if applicable) — one line in an amber-tinted box.

No paragraphs of explanation. If the diagram needs a paragraph to be understood, redraw the diagram.

## Verification step card

Each verification step is one `<article>`:

- **Title** — short, names the test.
- **Badge row** — test type (‘Unit’, ‘Integration’, ‘Feature’, ‘Performance’, ‘Static Analysis’, ‘Manual’).
- **Diagram** — the centerpiece. See ‘Diagram patterns’ below.
- **Check** — one sentence. What is verified.
- **Tests** — bullets, ≤6 words each.
- **ADR callout** (if applicable) — one line in an amber-tinted box.

## Assumption / Open Question card

Each assumption / open question is one `<article>`:

- **Title** — short, names the concern.
- **Badge row** — uncertainty (`High` = crimson, `Medium` = amber, `Low` = slate).
- **Files** — monospaced list, `font-mono text-sm`.
- **Diagram** — the centerpiece. See ‘Diagram patterns’ below.
- **Doubt** — one sentence.
- **Assumption** — one sentence.
- **Questions** — bullets, ≤6 words each.
- **ADR callout** (if applicable) — one line in an amber-tinted box.

## Diagram patterns

Pick the pattern that fits. Mix them. Don't make every diagram look the same — variety is part of the point.

### Mermaid graph (the workhorse for dependencies / call flow)

Use a Mermaid `flowchart` or `graph` when the point is "X calls Y calls Z, and look at the mess." Wrap it in a Tailwind-styled card so it doesn't feel parachuted in. Style with classDef to color leakage edges red and the deep module dark. Sequence diagrams work well for "before: 6 round-trips; after: 1."

```html
<div class="rounded-lg border border-slate-200 bg-white p-4">
  <pre class="mermaid">
    flowchart LR
      A[OrderHandler] --> B[OrderValidator]
      B --> C[OrderRepo]
      C -.leak.-> D[PricingClient]
      classDef leak stroke:#dc2626,stroke-width:2px;
      class C,D leak
  </pre>
</div>
```

### Hand-built boxes-and-arrows (when Mermaid's layout fights you)

Modules as `<div>`s with borders and labels. Arrows as inline SVG `<line>` or `<path>` elements positioned absolutely over a relative container. Reach for this when you want the "after" diagram to feel like one thick-bordered deep module with greyed-out internals — Mermaid won't render that with the right weight.

### Cross-section (good for layered shallowness)

Stack horizontal bands (`h-12 border-l-4`) to show layers a call passes through.  
Examples:
- 6 thin layers each doing nothing.
- 1 thick band labeled with the consolidated responsibility.

### Mass diagram (good for interface changes)

Two rectangles per module — one for interface surface area, one for implementation.  
Examples:
- interface rectangle is nearly as tall as the implementation rectangle (shallow).
- interface rectangle is short, implementation rectangle is tall (deep).

### Call-graph changes

Examples:
- a tree of function calls rendered as nested boxes.
- a tree of function calls collapsed into one box, with the now-internal calls shown faded inside it.

## Style guidance

- Lean editorial, not corporate-dashboard. Generous whitespace. Serif optional for headings (`font-serif` works well with stone/slate).
- Colour sparingly: one accent (emerald or indigo) plus red for leakage and amber for warnings.
- Keep diagrams ~320px tall so before/after sits comfortably side by side without scrolling.
- Use `text-xs uppercase tracking-wider` for module labels inside diagrams — they should read as schematic, not as UI.
- The only scripts are the Tailwind CDN and the Mermaid ESM import. The report is otherwise static — no app code, no interactivity beyond Mermaid's own rendering.

## Tone

Use ASD-STE100 Simplified Technical English, be tolerant with what you accept as ‘technical nouns’.

**Use exactly:** module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality.

**Never substitute:** component, service, unit (for module) · API, signature (for interface) · boundary (for seam) · layer, wrapper (for module, when you mean module).

**Changes bullets** name the change in glossary terms: *"locality: bugs concentrate in one module"*, *"leverage: one interface, N call sites"*, *"interface shrinks; implementation absorbs the wrappers"*. Don't write *"easier to maintain"* or *"cleaner code"* — those terms aren't in the glossary and don't earn their place.

No hedging, no throat-clearing, no "it's worth noting that…". If a sentence could be a bullet, make it a bullet. If a bullet could be cut, cut it.
