# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([START\nGreeting]) --> A1_OPEN

    A1_OPEN[Q: How would you describe\ntoday in one word?\nProductive / Mixed / Tough / Draining]
    A1_OPEN --> A1_DEC1{DEC1}

    A1_DEC1 -->|Productive or Mixed| A1_Q2_HIGH
    A1_DEC1 -->|Tough or Draining| A1_Q2_LOW

    A1_Q2_HIGH[Q: When something went well,\nwhat made it happen?\nPrepared / Team showed up /\nAdapted / Fell into place]
    A1_Q2_LOW[Q: When things got hard,\nwhat was your instinct?\nFound control / Waited /\nWorked around / Felt blocked]

    A1_Q2_HIGH --> A1_DEC2_HIGH{DEC2_HIGH}
    A1_Q2_LOW --> A1_DEC2_LOW{DEC2_LOW}

    A1_DEC2_HIGH -->|internal dominant| A1_REFLECT_INT
    A1_DEC2_HIGH -->|external dominant| A1_REFLECT_EXT
    A1_DEC2_LOW -->|internal dominant| A1_REFLECT_INT
    A1_DEC2_LOW -->|external dominant| A1_REFLECT_EXT

    A1_REFLECT_INT[REFLECTION: Ownership habit.\nYou saw your hand in things.]
    A1_REFLECT_EXT[REFLECTION: Circumstances pulled\nyour attention. That call you made\nstill counts.]

    A1_REFLECT_INT --> BRIDGE_1_2[BRIDGE: Now let's look\nat what you gave.]
    A1_REFLECT_EXT --> BRIDGE_1_2B[BRIDGE: Now let's look\nat what you gave.]

    BRIDGE_1_2 --> A2_OPEN
    BRIDGE_1_2B --> A2_OPEN

    A2_OPEN[Q: Think about one interaction today.\nHelped outside role / Stayed in lane /\nFelt unrecognized / Noticed struggling\nand stepped in]
    A2_OPEN --> A2_DEC1{DEC1}

    A2_DEC1 -->|contribution answer| A2_Q2_CONTRIB
    A2_DEC1 -->|entitlement answer| A2_Q2_ENTITLE

    A2_Q2_CONTRIB[Q: What was running through\nyour mind when you gave?\nSaw need and acted / Hoped noticed /\nFelt right anyway / Built goodwill]
    A2_Q2_ENTITLE[Q: What would have made\ntoday feel fairer?\nAcknowledgment / Equal weight /\nClearer expectations / Visible results]

    A2_Q2_CONTRIB --> A2_DEC2_CONTRIB{DEC2_CONTRIB}
    A2_Q2_ENTITLE --> A2_DEC2_ENTITLE{DEC2_ENTITLE}

    A2_DEC2_CONTRIB -->|contribution dominant| A2_REFLECT_CONTRIB
    A2_DEC2_CONTRIB -->|entitlement dominant| A2_REFLECT_ENTITLE
    A2_DEC2_ENTITLE -->|contribution dominant| A2_REFLECT_CONTRIB
    A2_DEC2_ENTITLE -->|entitlement dominant| A2_REFLECT_ENTITLE

    A2_REFLECT_CONTRIB[REFLECTION: You gave without\na transaction in mind.]
    A2_REFLECT_ENTITLE[REFLECTION: Tracking what you\nare owed makes it hard to\nsee what you are giving.]

    A2_REFLECT_CONTRIB --> BRIDGE_2_3[BRIDGE: How wide\nwas your view?]
    A2_REFLECT_ENTITLE --> BRIDGE_2_3B[BRIDGE: How wide\nwas your view?]

    BRIDGE_2_3 --> A3_OPEN
    BRIDGE_2_3B --> A3_OPEN

    A3_OPEN[Q: Who was in the frame\nduring today's hardest moment?\nNo one / My team /\nA harder-hit colleague /\nThe people we serve]
    A3_OPEN --> A3_DEC1{DEC1}

    A3_DEC1 -->|self answer| A3_Q2_SELF
    A3_DEC1 -->|other answer| A3_Q2_OTHER

    A3_Q2_SELF[Q: Carrying it alone —\nchoice or circumstance?\nChose not to involve /\nNo one would understand /\nJust happened / Did not want\nto be a burden]
    A3_Q2_OTHER[Q: What moved you\nto notice them?\nVisibly struggling /\nBeen there before /\nFelt lighter / Work only\nmatters if it works for them]

    A3_Q2_SELF --> A3_DEC2_SELF{DEC2_SELF}
    A3_Q2_OTHER --> A3_DEC2_OTHER{DEC2_OTHER}

    A3_DEC2_SELF -->|self dominant| A3_REFLECT_SELF
    A3_DEC2_SELF -->|other dominant| A3_REFLECT_OTHER
    A3_DEC2_OTHER -->|other dominant| A3_REFLECT_OTHER
    A3_DEC2_OTHER -->|self dominant| A3_REFLECT_SELF

    A3_REFLECT_SELF[REFLECTION: Frame was mostly yours.\nIs there someone nearby whose\nexperience you did not notice?]
    A3_REFLECT_OTHER[REFLECTION: You held more than\nyour own experience. That outward\norientation is a source of meaning.]

    A3_REFLECT_SELF --> SUMMARY_DEC{SUMMARY_DEC\naxis1 x axis2}
    A3_REFLECT_OTHER --> SUMMARY_DEC

    SUMMARY_DEC -->|internal + contribution| SUMMARY_INT_CONT
    SUMMARY_DEC -->|internal + entitlement| SUMMARY_INT_ENT
    SUMMARY_DEC -->|external + contribution| SUMMARY_EXT_CONT
    SUMMARY_DEC -->|external + entitlement| SUMMARY_EXT_ENT

    SUMMARY_INT_CONT[SUMMARY: Ownership + generosity.\nCarry it forward.] --> END
    SUMMARY_INT_ENT[SUMMARY: Driver's seat but\ntracking the ledger. What\ndo you have to give?] --> END
    SUMMARY_EXT_CONT[SUMMARY: Felt like a passenger,\nbut still gave. Contribution\nreminds you of your agency.] --> END
    SUMMARY_EXT_ENT[SUMMARY: Things happened to you.\nFind one thing to move,\none thing to give.] --> END

    END([END\nSee you tomorrow.])
```

## Node Count Summary

| Type       | Count | Node IDs |
|------------|-------|----------|
| start      | 1     | START |
| question   | 8     | A1_OPEN, A1_Q2_HIGH, A1_Q2_LOW, A2_OPEN, A2_Q2_CONTRIB, A2_Q2_ENTITLE, A3_OPEN, A3_Q2_SELF, A3_Q2_OTHER |
| decision   | 8     | A1_DEC1, A1_DEC2_HIGH, A1_DEC2_LOW, A2_DEC1, A2_DEC2_CONTRIB, A2_DEC2_ENTITLE, A3_DEC1, A3_DEC2_SELF, A3_DEC2_OTHER, SUMMARY_DEC |
| reflection | 6     | A1_REFLECT_INT, A1_REFLECT_EXT, A2_REFLECT_CONTRIB, A2_REFLECT_ENTITLE, A3_REFLECT_SELF, A3_REFLECT_OTHER |
| bridge     | 4     | BRIDGE_1_2, BRIDGE_1_2B, BRIDGE_2_3, BRIDGE_2_3B |
| summary    | 4     | SUMMARY_INT_CONT, SUMMARY_INT_ENT, SUMMARY_EXT_CONT, SUMMARY_EXT_ENT |
| end        | 1     | END |
| **Total**  | **35**| |

## Possible Paths

Every session takes exactly this shape:

START → A1_OPEN → [A1_Q2_HIGH or A1_Q2_LOW] → [A1_REFLECT_INT or A1_REFLECT_EXT]
→ [BRIDGE] → A2_OPEN → [A2_Q2_CONTRIB or A2_Q2_ENTITLE] → [A2_REFLECT_CONTRIB or A2_REFLECT_ENTITLE]
→ [BRIDGE] → A3_OPEN → [A3_Q2_SELF or A3_Q2_OTHER] → [A3_REFLECT_SELF or A3_REFLECT_OTHER]
→ SUMMARY_DEC → [one of 4 summaries] → END

Total distinct paths: 2 (Axis1 branch) x 2 (Axis1 reflect) x 2 (Axis2 branch) x 2 (Axis2 reflect) x 2 (Axis3 branch) x 2 (Axis3 reflect) x 4 (summaries) = 64 paths before summary, resolved into 4 endings.
