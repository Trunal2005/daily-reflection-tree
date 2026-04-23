# Daily Reflection Tree — Visual Diagram

> Rendered with Mermaid. Paste into [mermaid.live](https://mermaid.live) for full interactive view.

```mermaid
flowchart TD
    START([🌙 START\nGood evening...]) --> A1_OPEN

    subgraph AXIS1 ["🔵 AXIS 1: Locus — Victim vs Victor"]
        A1_OPEN[Q: Weather report of your day?]
        A1_OPEN -->|Sunny/Mixed| A1_D1{Decision}
        A1_OPEN -->|Stormy| A1_D1
        A1_OPEN -->|Unpredictable| A1_D1

        A1_D1 -->|Sunny/Mixed| A1_Q1_HIGH[Q: What made things go well?]
        A1_D1 -->|Cloudy/Mixed| A1_Q1_MID[Q: First instinct when things failed?]
        A1_D1 -->|Stormy| A1_Q1_LOW[Q: What did you do in hardest moment?]

        A1_Q1_HIGH -->|Prepared/Adapted| A1_D2_H{Decision}
        A1_Q1_HIGH -->|Lucky/Others| A1_D2_H
        A1_Q1_MID -->|Self-reflection/Workaround| A1_D2_M{Decision}
        A1_Q1_MID -->|Blamed setup/Felt passive| A1_D2_M
        A1_Q1_LOW -->|Found control/Pushed| A1_D2_L{Decision}
        A1_Q1_LOW -->|Waited/Shut down| A1_D2_L

        A1_D2_H -->|Internal| A1_Q2_INT[Q: What did you do with uncertainty?]
        A1_D2_H -->|External| A1_Q2_EXT[Q: Was there one moment of choice?]
        A1_D2_M -->|Internal| A1_Q2_INT
        A1_D2_M -->|External| A1_Q2_EXT
        A1_D2_L -->|Internal| A1_Q2_INT
        A1_D2_L -->|External| A1_Q2_EXT

        A1_Q2_INT -->|Made call/Asked then decided| R1_SI[💬 Reflection:\nYou stayed in driver's seat]
        A1_Q2_INT -->|Stalled/Followed| R1_MI[💬 Reflection:\nYou had agency, used it sometimes]
        A1_Q2_EXT -->|Yes - found choice| R1_ME[💬 Reflection:\nFound at least one hand on wheel]
        A1_Q2_EXT -->|Not really| R1_SE[💬 Reflection:\nReactive ≠ Powerless. Try one step earlier]
    end

    R1_SI --> BRIDGE12
    R1_MI --> BRIDGE12
    R1_ME --> BRIDGE12
    R1_SE --> BRIDGE12
    BRIDGE12[🌉 BRIDGE 1→2\nFrom navigation to giving]

    subgraph AXIS2 ["🟢 AXIS 2: Orientation — Contribution vs Entitlement"]
        A2_OPEN[Q: After an interaction, what stayed with you?]
        BRIDGE12 --> A2_OPEN

        A2_OPEN -->|Others' needs/Went beyond| A2_D1{Decision}
        A2_OPEN -->|How I came across| A2_D1
        A2_OPEN -->|Whether I got credit| A2_D1

        A2_D1 -->|Contribution signals| A2_Q1_C[Q: Where did your energy go?]
        A2_D1 -->|Mixed signals| A2_Q1_M[Q: Did you make someone's work easier?]
        A2_D1 -->|Entitlement signals| A2_Q1_E[Q: Did you notice someone else's effort?]

        A2_Q1_C --> A2_D2C{Decision}
        A2_Q1_M --> A2_D2M{Decision}
        A2_Q1_E --> A2_D2E{Decision}

        A2_D2C -->|Strong contribution| A2_Q2_C[Q: Why did you help? Honest reason?]
        A2_D2C -->|Mixed| A2_Q2_MID[Q: Moment you could have helped but didn't?]
        A2_D2C -->|Entitlement| A2_Q2_E[Q: What would make it a giving day?]
        A2_D2M -->|Contrib| A2_Q2_C
        A2_D2M -->|Mid| A2_Q2_MID
        A2_D2M -->|Entitle| A2_Q2_E
        A2_D2E -->|Contrib| A2_Q2_C
        A2_D2E -->|Mid| A2_Q2_MID
        A2_D2E -->|Entitle| A2_Q2_E

        A2_Q2_C -->|It needed doing/I care| R2_SC[💬 Quiet contribution.\nPeople felt it.]
        A2_Q2_C -->|Mixed motives| R2_MC[💬 Mixed motives are fine.\nNotice pure giving sometime.]
        A2_Q2_MID --> R2_MC
        A2_Q2_E -->|Depleted| R2_ME[💬 Depleted signal.\nSomething needs to change.]
        A2_Q2_E -->|Long pattern| R2_SE[💬 Entitlement from unrecognized effort.\nWhat needs refilling?]
    end

    R2_SC --> BRIDGE23
    R2_MC --> BRIDGE23
    R2_ME --> BRIDGE23
    R2_SE --> BRIDGE23
    BRIDGE23[🌉 BRIDGE 2→3\nFrom giving to who was in your view]

    subgraph AXIS3 ["🟠 AXIS 3: Radius — Self vs Others"]
        A3_OPEN[Q: Whose experience were you thinking about in your biggest challenge?]
        BRIDGE23 --> A3_OPEN

        A3_OPEN -->|Just mine| A3_D1{Decision}
        A3_OPEN -->|Me + team| A3_D1
        A3_OPEN -->|Someone else/Customer| A3_D1

        A3_D1 -->|Self| A3_Q1_S[Q: Was anyone around you struggling?]
        A3_D1 -->|Mid| A3_Q1_M[Q: Did you think about downstream impact?]
        A3_D1 -->|Other| A3_Q1_O[Q: Did it cost you something to act?]

        A3_Q1_S --> A3_D2S{Decision}
        A3_Q1_M --> A3_D2M{Decision}
        A3_Q1_O --> A3_D2O{Decision}

        A3_D2S -->|Noticed/Noted| A3_Q2_MID2[Q: Did awareness change your actions?]
        A3_D2S -->|Unaware| A3_Q2_S[Q: Is there someone your work affects?]
        A3_D2M -->|Downstream thought| A3_Q2_O[Q: How did other-oriented work feel?]
        A3_D2M -->|Passive awareness| A3_Q2_MID2
        A3_D2O -->|Cost something| A3_Q2_O
        A3_D2O -->|Convenient| A3_Q2_MID2

        A3_Q2_S -->|Connected feeling| R3_MS[💬 That glimpse is the edge.\nExpand it tomorrow.]
        A3_Q2_S -->|Disconnected| R3_SS[💬 Find one person.\nJust look. That's where it starts.]
        A3_Q2_MID2 -->|Changed action| R3_SO[💬 Awareness + action = transcendence.]
        A3_Q2_MID2 -->|Passive| R3_MS
        A3_Q2_O -->|More meaningful| R3_SO[💬 Self-transcendence.\nMaslow called this the peak.]
        A3_Q2_O -->|Cost but worth it| R3_MO[💬 Costly contribution builds\ntrust and meaning.]
    end

    R3_SO --> SUMMARY
    R3_MO --> SUMMARY
    R3_MS --> SUMMARY
    R3_SS --> SUMMARY

    SUMMARY[📋 SUMMARY\nAxis signals + interpolated reflections]
    SUMMARY --> END([✨ END\nSee you tomorrow.])
```

---

## Node Count Summary

| Type | Count |
|------|-------|
| start | 1 |
| question | 16 |
| decision | 13 |
| reflection | 12 |
| bridge | 2 |
| summary | 1 |
| end | 1 |
| **Total** | **46** |

## Possible Paths

Every path through the tree passes through exactly:
- 1 start → 5–6 questions → 5–6 decisions → 3 reflections → 2 bridges → 1 summary → 1 end

Minimum path length: ~14 nodes  
Maximum path length: ~18 nodes
