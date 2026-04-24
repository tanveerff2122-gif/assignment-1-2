# Write-Up: Daily Reflection Tree Design Rationale

## Why These Specific Questions

The first design constraint I set for myself was: every question must have wrong answers that don't feel wrong. If an employee reads option B and thinks "I would never say that about myself," the question has failed — it's just screening, not reflecting. Every option had to be something a real person might genuinely select without shame.

**Axis 1 opening (A1_OPEN):** "How would you describe today in one word?" is the softest possible entry point. It asks for no analysis — just a felt sense. Productive, Mixed, Tough, Draining. The key design decision here was routing: Productive and Mixed share a branch (the day had some wins to examine), while Tough and Draining share another (the day had friction to examine). Mixed is important — people often describe days as mixed when they had both agency and helplessness, and routing them toward the "high" branch lets the follow-up reveal that.

**A1_Q2_HIGH and A1_Q2_LOW:** These are the actual Locus of Control questions, but asked obliquely. Instead of "do you have an internal or external locus?" — which no one can answer honestly about themselves — I ask what happened when things went well or hard. Rotter's original 1954 scale uses forced-choice between attributions: effort vs luck, persistence vs circumstances. I kept that structure but softened the language. "It just fell into place" is a genuine way real people describe fortunate outcomes; it signals external attribution without sounding like a pathology.

**Axis 2 (A2_OPEN, A2_Q2_*):** The contribution/entitlement distinction is the one most invisible to the person holding it. Campbell et al. (2004) note that entitled people don't experience their entitlement — they experience a world that keeps failing to give them what they deserve. So the questions can't name the thing directly. Instead: "which of these best describes one interaction today?" gives the employee four real scenarios. The entitlement options (feeling unrecognized, staying in lane) aren't framed as failures — they're just honest descriptions of days most people have had.

The follow-up on the entitlement branch — "what would have made today feel fairer?" — is designed to surface the frame without judgment. Someone who wants clearer expectations is arguably making a reasonable demand; someone who wants acknowledgment from their manager is revealing a ledger they're running. The signal assigns both to "entitlement" at different weights depending on accumulated signals, but the reflection never uses that word.

**Axis 3 (A3_OPEN, A3_Q2_*):** Maslow's 1969 paper on self-transcendence, and Batson's work on perspective-taking, both suggest that the move from self-focus to other-focus isn't moral — it's cognitive. You have to actually imagine another person's experience. So A3_OPEN asks "who was in the frame?" — a spatial metaphor that makes the question feel descriptive rather than evaluative. The options move from narrow (no one) to wide (the people we serve), and I placed "my immediate team" in the self-centric branch deliberately: team-framing is still in-group framing, not transcendence.

The follow-up questions are different for each branch:
- Self branch: "was that a choice, or did it just happen?" — this introduces the possibility that isolation isn't inevitable, without pushing.
- Other branch: "what moved you to notice them?" — this deepens the reflection rather than testing it further, because the employee has already shown outward orientation.

---

## How I Designed the Branching

The core branching logic is a two-layer system:

**Layer 1 — Answer routing:** The first decision after each opening question routes based on the literal answer chosen. Productive/Mixed → high-day branch; Tough/Draining → hard-day branch. Contribution answers → contribution follow-up; entitlement answers → entitlement follow-up.

**Layer 2 — Signal tallies:** After both questions in each axis, a decision node checks accumulated signals (axis1:internal vs axis1:external). The dominant signal routes to the reflection. This means an employee who answered "The right people showed up" (external) on the high question, but then chose "Find what I could still control" (internal) on a hypothetical low day (or in a mixed reading), would be assessed holistically — not just on their last answer.

**Trade-offs:**

The biggest trade-off was depth vs. clarity. I could have added a third question per axis, which would make the signal tallies more reliable (three data points instead of two). I chose not to because the session needs to fit within 10-12 minutes at the end of a tiring day. Three questions per axis would create fatigue; the employee would start clicking without reading. Two questions — an opening and a follow-up — gives enough signal while respecting attention.

A second trade-off: I used the same A2_OPEN regardless of Axis 1 result. I considered creating two versions of A2_OPEN — one for internal-axis employees that starts from "given you took ownership today, how did that show up in your interactions?" and one for external-axis employees. I chose against it because the bridge node already does this transitional work ("you've thought about how you handled things — now let's look at what you gave"), and duplicating A2_OPEN would have nearly doubled the tree size without proportional gain.

The summary decision uses axis1 and axis2 dominants only (four combinations), with axis3 interpolated as text within each summary. This keeps the summary count manageable (4 instead of 8) while still personalizing the ending. The axis3 result appears as "wide" or "narrow" view language embedded in the summary text.

---

## Psychological Sources

**Locus of Control — Julian Rotter (1954):** The core construct for Axis 1. Rotter distinguished between internal (outcomes caused by one's own behavior) and external (outcomes caused by luck, chance, powerful others) attributions. His original scale used forced-choice pairs; I adapted this structure into single-question options. The key insight from Rotter is that this is a stable belief that nonetheless responds to framing — asking someone to attribute a specific outcome (rather than attributing outcomes in general) gives a more honest read.

**Growth vs Fixed Mindset — Carol Dweck (2006):** Dweck's contribution was to show that Locus of Control isn't just about past attribution — it's about expectations of future changeability. "I adapted when things shifted" (internal, A1_Q2_HIGH) captures both: ownership of the past response, and a belief that adaptation was possible. "It just fell into place" captures external attribution combined with fixed-mindset luck dependence.

**Psychological Entitlement — Campbell, Bonacci, Shelton, Exline, Bushman (2004):** Entitlement is defined as a stable belief that one deserves more than others. The key design implication: entitled people don't describe themselves as entitled. They describe a world that is perpetually unfair. This is why A2_Q2_ENTITLE asks "what would have made today feel fairer?" — it meets the employee where they are (a felt sense of unfairness) without diagnosing.

**Organizational Citizenship Behavior — Organ (1988):** OCB is discretionary effort beyond the formal job role — helping colleagues, improving processes, volunteering. The contribution options in A2_OPEN deliberately invoke OCB: "helped someone outside my formal role," "noticed someone struggling and stepped in." These are Organ's altruism and conscientiousness dimensions, compressed into recognizable moments.

**Self-Transcendence — Maslow (1969):** Maslow's final addition to his hierarchy placed self-transcendence above self-actualization: the orientation toward something beyond oneself as the highest form of human motivation. This informed Axis 3 entirely. The spectrum from "no one was in the frame" to "the people our work ultimately serves" is a transcendence spectrum — not a morality spectrum. The reflection for the self-centric branch doesn't shame; it opens a question.

**Perspective-Taking — Batson (2011):** Batson distinguished between imagining how another person feels (imagine-other perspective) and imagining oneself in another's situation (imagine-self perspective). The A3_Q2_OTHER follow-up — "thinking about them made my own situation feel lighter" — captures this: the employee isn't just feeling sorry for someone, they're cognitively reframing their own experience through another's lens.

---

## What I Would Improve With More Time

**1. Per-axis memory interpolation in follow-up questions.** Currently, A2_OPEN does not reference what Axis 1 surfaced. With more time, I would create two versions of A2_OPEN: one that opens from an internal-axis frame ("you stayed in your own lane today — in your interactions, what did that look like?") and one that opens from an external frame ("when things felt out of your control, how did that show up in how you treated the people around you?"). This would make the tree feel like one continuous conversation rather than three related surveys.

**2. A negative-feedback path.** Currently, the tree has no mechanism for an employee who is in real distress — who selects "Draining," "Felt blocked," "Felt my effort was unrecognized," and "No one was in the frame." The reflections handle this path with care, but the summary (SUMMARY_EXT_ENT) could feel blunt to someone who is genuinely suffering rather than habitually entitled. A fourth node type — a "pause" or "anchor" node that activates when all three axes score at the negative pole — would offer a different, softer close for those sessions.

**3. Longitudinal state.** This tool has no memory of yesterday. With a persistence layer, the summary could reference patterns: "this is the third time this week you've described today as 'draining.'" That kind of observation is the difference between a nightly exercise and a genuine growth tool. The tree structure already supports this — signal tallies could be accumulated across sessions, not just within one.

**4. Question rotation.** Using the same eight questions every evening for three months will produce habitual, unconsidered answers. A pool of 3-4 question variants per slot, selected by a simple rotation or random seed, would keep the reflection fresh without sacrificing determinism.

**5. Tone calibration on summary.** The four summaries are written in a single register. In practice, an employee on the INT_CONT path (strong day, gave a lot) might need a different tone than one on the EXT_ENT path (hard day, felt overlooked). With more time, I would test these summaries with real readers and likely soften the EXT_ENT ending further — it currently risks reading as prescriptive.
