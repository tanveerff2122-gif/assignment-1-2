# Daily Reflection Tree — Submission

DT Fellowship Assignment: The Daily Reflection Tree

---

## Repository Structure

```
tree/
  reflection-tree.json          Part A — the full tree (35 nodes)
  tree-diagram.md               Part A — Mermaid diagram of all paths

agent/
  agent.py                      Part B — CLI agent, Python 3, no dependencies

transcripts/
  persona-1-victim-entitled-selfcentric.md    Part B — sample run, negative path
  persona-2-victor-contributing-altrocentric.md   Part B — sample run, positive path

write-up.md                     Part A — design rationale (question choices, psychology, trade-offs)
README.md                       This file
```

---

## How to Read the Tree

Open `tree/reflection-tree.json`. Each object is one node. Fields:

- `id` — unique identifier
- `type` — start / question / decision / reflection / bridge / summary / end
- `text` — what the employee sees. `{NODE_ID.answer}` is replaced with their earlier answer at runtime. `{axis1.dominant}` etc. are replaced with the session's signal tally result.
- `options` — array of fixed choices shown to the employee (question nodes only)
- `optionSignals` — maps each option string to a signal like `"axis1:internal"`. The agent tallies these as the employee answers.
- `routes` — array of `{condition, target}` objects used by decision nodes to route silently.
- `signal` — a signal applied when this node is reached (used on reflection nodes to count the dominant pole)
- `target` — default next node for non-decision types

You can trace any conversation path through the JSON without running any code.

---

## How to Run the Agent

Requirements: Python 3.6 or later. No external packages needed.

```bash
cd agent
python agent.py
```

Or point it at the tree file explicitly:

```bash
python agent.py ../tree/reflection-tree.json
```

The agent loads the tree, starts at `START`, and walks the employee through the session. All branching is determined by the answers given — no randomness, no API calls.

---

## Tree Stats

| Metric | Count | Requirement |
|--------|-------|-------------|
| Total nodes | 35 | 25+ |
| Question nodes | 9 | 8+ |
| Decision nodes | 10 | 4+ |
| Reflection nodes | 6 | 4+ |
| Bridge nodes | 4 | 2+ |
| Summary nodes | 4 | 1+ |
| Axes covered | 3 | All 3 |
| Options per question | 4 | 3-5 |

---

## Three Axes

Axis 1 — Locus (Victim vs Victor)
  Grounded in Rotter (1954) Locus of Control and Dweck (2006) Growth Mindset.
  Questions surface attribution patterns — did the employee see their hand in outcomes?

Axis 2 — Orientation (Contribution vs Entitlement)
  Grounded in Campbell et al. (2004) Psychological Entitlement
  and Organ (1988) Organizational Citizenship Behaviour.
  Questions surface whether the employee's frame is giving or receiving.

Axis 3 — Radius (Self-Centric vs Altrocentric)
  Grounded in Maslow (1969) Self-Transcendence
  and Batson (2011) Perspective-Taking.
  Questions surface how wide the employee's field of concern was during the day.

---

## Signal Logic

As the employee answers questions, signals are tallied in session state:

  axis1:internal / axis1:external
  axis2:contribution / axis2:entitlement
  axis3:self / axis3:other

Decision nodes compare tallies to route to the appropriate reflection.
Summary nodes are chosen based on axis1.dominant x axis2.dominant (4 combinations).
Axis3 result is interpolated as text ("wide" or "narrow") inside the summary.

Same answers always produce the same path. No randomness. No LLM.
