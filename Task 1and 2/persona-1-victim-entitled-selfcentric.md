# Transcript — Persona 1: Victim / Entitled / Self-Centric

**Character:** Arjun, mid-level analyst. Has been passed over for a project lead role.
Feels overworked and underappreciated. Tends to attribute outcomes to others' behaviour
and the organisation's politics.

---

============================================================
  DAILY REFLECTION
============================================================

Good evening. Before you close out today, take a few minutes with yourself.
This isn't a report card — it's a mirror. Answer honestly,
even if the answer is uncomfortable.

[Press Enter to begin]

------------------------------------------------------------

How would you describe today in one word?

  1. Productive
  2. Mixed
  3. Tough
  4. Draining

  Your choice (enter number): 4

  → Draining

------------------------------------------------------------

[DECISION: A1_DEC1]
  answer(A1_OPEN) = Draining → matches Tough|Draining
  → route to A1_Q2_LOW

------------------------------------------------------------

You called today 'Draining'. When things got hard,
what was your first instinct?

  1. Find what I could still control
  2. Wait and see how things unfolded
  3. Work around the obstacle somehow
  4. Feel blocked by something I couldn't change

  Your choice (enter number): 4

  → Feel blocked by something I couldn't change

  [Signal applied: axis1:external]

[DECISION: A1_DEC2_LOW]
  axis1 signals — internal: 0, external: 1
  external dominant → route to A1_REFLECT_EXT

------------------------------------------------------------

  A 'Draining' day has a way of pulling attention toward what others
  did or didn't do — toward the weather, the system, the circumstances.
  That's human. But somewhere in today, you made a call.
  It might have been small. It still counts.

[Press Enter to continue]

------------------------------------------------------------

  You've thought about how you handled today. Now let's look at
  what you gave.

------------------------------------------------------------

Think about one interaction you had today — with a colleague,
your manager, or someone you work alongside.
Which of these best describes what happened?

  1. I helped someone with something outside my formal role
  2. I did what was expected and stayed in my lane
  3. I felt my effort deserved more recognition than it got
  4. I noticed someone struggling and stepped in

  Your choice (enter number): 3

  → I felt my effort deserved more recognition than it got

  [Signal applied: axis2:entitlement]

[DECISION: A2_DEC1]
  answer(A2_OPEN) = "I felt my effort deserved more recognition than it got"
  → matches entitlement answer → route to A2_Q2_ENTITLE

------------------------------------------------------------

What would have made today feel fairer to you?

  1. A simple acknowledgment from my manager
  2. My teammates pulling equal weight
  3. Clearer expectations from the start
  4. Seeing that my work actually made a difference

  Your choice (enter number): 1

  → A simple acknowledgment from my manager

  [Signal applied: axis2:entitlement]

[DECISION: A2_DEC2_ENTITLE]
  axis2 signals — contribution: 0, entitlement: 2
  entitlement dominant → route to A2_REFLECT_ENTITLE

------------------------------------------------------------

  You were aware today of what you weren't getting — recognition,
  fairness, equal effort. That awareness isn't wrong. But notice:
  when you're tracking what you're owed, it's hard to see what
  you're giving. Both things are happening at the same time.

[Press Enter to continue]

------------------------------------------------------------

  You've thought about what you gave today. Now, one last lens —
  how wide was your view?

------------------------------------------------------------

When you picture today's hardest moment, who else was in the frame?

  1. No one — it was mine to handle
  2. My immediate team
  3. A colleague who had it harder than me
  4. The people our work is ultimately meant to serve

  Your choice (enter number): 1

  → No one — it was mine to handle

  [Signal applied: axis3:self]

[DECISION: A3_DEC1]
  answer(A3_OPEN) = "No one — it was mine to handle" → matches self answer
  → route to A3_Q2_SELF

------------------------------------------------------------

Carrying today largely on your own — was that a choice,
or did it just happen that way?

  1. I chose not to involve others
  2. I didn't think anyone else would understand
  3. I'm not sure — it just ended up that way
  4. I didn't want to be a burden to anyone

  Your choice (enter number): 2

  → I didn't think anyone else would understand

  [Signal applied: axis3:self]

[DECISION: A3_DEC2_SELF]
  axis3 signals — self: 2, other: 0
  self dominant → route to A3_REFLECT_SELF

------------------------------------------------------------

  Today's frame was mostly yours — your challenge, your stress,
  your problem. That kind of focus isn't selfishness; sometimes
  it's just survival. But here's a question worth sitting with
  tonight: is there someone nearby whose experience of today
  you didn't notice?

[Press Enter to continue]

[DECISION: SUMMARY_DEC]
  axis1.dominant = external
  axis2.dominant = entitlement
  → route to SUMMARY_EXT_ENT

============================================================
  YOUR REFLECTION FOR TODAY
============================================================

Today felt like things were happening to you rather than through you
— circumstances, other people, the system. And the focus stayed
largely on what you weren't getting. Your view today extended narrow.
The invitation for tomorrow: find one thing you can move, and one
thing you can give — without waiting for the conditions to be right first.

[Press Enter to close]

------------------------------------------------------------

  That's it for today. See you tomorrow evening.

---

## Path Trace

| Step | Node | Type | Key Answer / Signal |
|------|------|------|---------------------|
| 1 | START | start | — |
| 2 | A1_OPEN | question | Draining |
| 3 | A1_DEC1 | decision | → A1_Q2_LOW |
| 4 | A1_Q2_LOW | question | Feel blocked → axis1:external |
| 5 | A1_DEC2_LOW | decision | external dominant → A1_REFLECT_EXT |
| 6 | A1_REFLECT_EXT | reflection | axis1:external +1 |
| 7 | BRIDGE_1_2B | bridge | → A2_OPEN |
| 8 | A2_OPEN | question | Felt effort unrecognized → axis2:entitlement |
| 9 | A2_DEC1 | decision | → A2_Q2_ENTITLE |
| 10 | A2_Q2_ENTITLE | question | Acknowledgment from manager → axis2:entitlement |
| 11 | A2_DEC2_ENTITLE | decision | entitlement dominant → A2_REFLECT_ENTITLE |
| 12 | A2_REFLECT_ENTITLE | reflection | axis2:entitlement +1 |
| 13 | BRIDGE_2_3B | bridge | → A3_OPEN |
| 14 | A3_OPEN | question | No one — mine to handle → axis3:self |
| 15 | A3_DEC1 | decision | → A3_Q2_SELF |
| 16 | A3_Q2_SELF | question | No one would understand → axis3:self |
| 17 | A3_DEC2_SELF | decision | self dominant → A3_REFLECT_SELF |
| 18 | A3_REFLECT_SELF | reflection | axis3:self +1 |
| 19 | SUMMARY_DEC | decision | external + entitlement → SUMMARY_EXT_ENT |
| 20 | SUMMARY_EXT_ENT | summary | shown |
| 21 | END | end | — |

**Final state:**
- axis1: external:2 (reflected + question)
- axis2: entitlement:3 (question x2 + reflected)
- axis3: self:3 (question x2 + reflected)
- Summary: SUMMARY_EXT_ENT
