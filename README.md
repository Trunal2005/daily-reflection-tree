# 🌙 Daily Reflection Tree

> A deterministic CLI agent that walks an employee through a psychologically-grounded end-of-day reflection — no LLM at runtime, no internet required.

---

## 📌 What This Project Does

The **Daily Reflection Tree** is a structured decision-tree tool that guides an employee through a personalized end-of-day reflection in about 5–8 minutes. The agent asks a series of adaptive questions across three psychological axes, then generates a tailored summary based on the employee's responses — all through the terminal.

Every question the agent asks, and every reflection it shows, is determined by the employee's previous answers. The branching is fully deterministic and transparent (no black-box AI model involved at runtime).

---

## 🧠 The Three Axes

The reflection is built on three research-backed psychological dimensions:

| Axis | Concept | Poles | Source |
|------|---------|-------|--------|
| **Axis 1 — Locus of Control** | How much agency did you feel today? | Internal ↔ External | Rotter (1954), Dweck (2006) |
| **Axis 2 — Orientation** | Were you giving or expecting? | Contribution ↔ Entitlement | Organ (1988), Campbell et al. (2004) |
| **Axis 3 — Radius of Concern** | Who was in your field of view? | Self ↔ Other | Maslow (1969), Batson (2011) |

Each question is designed so that no option feels obviously "right" — the goal is honest self-reporting, not performing wellness.

---

## 🗂️ Project Structure

```
daily-reflection-tree/
│
├── agent/
│   └── agent.py                  # CLI agent — the main runner
│
├── tree/
│   ├── reflection-tree.json      # The full decision tree (57 nodes)
│   └── tree-diagram.md           # Mermaid flowchart of the tree
│
├── transcripts/
│   ├── persona-1-transcript.md   # Full session for Persona 1 (Rohan)
│   └── persona-2-transcript.md   # Full session for Persona 2 (Priya)
│
├── simulate.py                   # Headless simulation runner (both personas)
├── validator.py                  # Tree integrity checker
├── write-up.md                   # Design rationale & academic sources
└── README.md
```

---

## ⚡ Quick Start

**Requirements:** Python 3.8+  No external dependencies.

```bash
# Clone the repo
git clone https://github.com/Trunal2005/daily-reflection-tree.git
cd daily-reflection-tree

# Run the interactive agent
python agent/agent.py

# Run with auto-saved transcript
python agent/agent.py --transcript

# Point to a custom tree file
python agent/agent.py --tree path/to/reflection-tree.json
```

---

## 🖥️ Terminal Output — What It Looks Like

### Startup Screen

```
══════════════════════════════════════════════════════════════════════
  🌙  Daily Reflection Tree
  A guided end-of-day reflection
══════════════════════════════════════════════════════════════════════

  Good evening. You made it through another day.

  This isn't an evaluation. There's no right answer.
  Just an honest look at how you showed up — and what
  that tells you about tomorrow.

  Ready?

  [ Begin → press Enter ]
```

### A Question Node

```
══════════════════════════════════════════════════════════════════════
  🌙  Daily Reflection Tree
  A guided end-of-day reflection
══════════════════════════════════════════════════════════════════════

  Let's start simply. If today were a weather report,
  what would it be?

  1  Sunny — things went mostly my way
  2  Partly cloudy — mixed bag
  3  Stormy — it was genuinely hard
  4  Unpredictable — I never knew what was coming

  Your choice (number): _
```

### A Reflection Node

```
·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·

  Today, the current felt stronger than you. That happens.

  Here's what's worth sitting with: you weren't powerless —
  you were **reactive**. Those aren't the same thing. Reactive
  means you had energy, you had opinions, you cared enough
  to feel frustrated.

  Tomorrow, see if you can put that energy one step earlier —
  before the reaction.

·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
```

### Summary Screen (end of session)

```
  📋  Your Reflection Summary
──────────────────────────────────────────────────────────────────────

  Here's what today looked like:

  Agency (Axis 1 — Locus): You leaned external today.
  Things felt like they were happening to you. Tomorrow,
  look for one small choice.

  Contribution (Axis 2 — Orientation): You were in entitlement mode.
  You were in receiving mode. Notice what needs refilling.

  Radius (Axis 3 — Who was in your view): Your circle of concern
  was self today. Narrow — you were inside your own frame.
  That's okay. Try widening it tomorrow.

  You said the day felt like: "Stormy — it was genuinely hard"

  Today was heavy in a particular way — everything felt like it
  came at you, and not enough came back. That combination is
  exhausting. Something needs to change — in your situation or
  your frame. Take that seriously.

  See you tomorrow. Sleep well.
──────────────────────────────────────────────────────────────────────
```

---

## 🔁 Running the Simulation (Headless)

The `simulate.py` script runs both test personas through the tree without any user input, printing every node visited and the final axis signals.

```bash
cd agent
python ../simulate.py
```

### Simulation Output

```
============================================================
  Simulating: Persona 1 — Rohan (External / Entitlement / Self)
============================================================
  -> START                          (start)
  -> A1_OPEN                        (question)
  -> A1_D_OPEN                      (decision)
  -> A1_Q1_LOW                      (question)
  -> A1_D_Q1_LOW                    (decision)
  -> A1_Q2_EXTERNAL                 (question)
  -> A1_D_Q2_EXT                    (decision)
  -> A1_REFLECT_STRONG_EXT          (reflection)
  -> BRIDGE_1_2                     (bridge)
  -> A2_OPEN                        (question)
  -> A2_D_OPEN                      (decision)
  -> A2_Q1_ENTITLE                  (question)
  -> A2_D_Q1_E                      (decision)
  -> A2_Q2_ENTITLE                  (question)
  -> A2_D_Q2_E                      (decision)
  -> A2_REFLECT_STRONG_ENTITLE      (reflection)
  -> BRIDGE_2_3                     (bridge)
  -> A3_OPEN                        (question)
  -> A3_D_OPEN                      (decision)
  -> A3_Q1_SELF                     (question)
  -> A3_D_Q1_S                      (decision)
  -> A3_Q2_SELF                     (question)
  -> A3_D_Q2_S                      (decision)
  -> A3_REFLECT_STRONG_SELF         (reflection)
  -> SUMMARY                        (summary)
  -> END                            (end)

  Axis Signals:
    Axis 1 (Locus):             external  | signals: {'internal': 0, 'external': 2}
    Axis 2 (Orientation):    entitlement  | signals: {'contribution': 0, 'entitlement': 3}
    Axis 3 (Radius):                self  | signals: {'other': 0, 'mid': 0, 'self': 3}
  Result: REACHED END

============================================================
  Simulating: Persona 2 — Priya (Internal / Contribution / Other)
============================================================
  -> START                          (start)
  -> A1_OPEN                        (question)
  -> A1_D_OPEN                      (decision)
  -> A1_Q1_HIGH                     (question)
  -> A1_D_Q1                        (decision)
  -> A1_Q2_INTERNAL                 (question)
  -> A1_D_Q2_INT                    (decision)
  -> A1_REFLECT_STRONG_INT          (reflection)
  -> BRIDGE_1_2                     (bridge)
  -> A2_OPEN                        (question)
  -> A2_D_OPEN                      (decision)
  -> A2_Q1_CONTRIB                  (question)
  -> A2_D_Q1_C                      (decision)
  -> A2_Q2_CONTRIB                  (question)
  -> A2_D_Q2_C                      (decision)
  -> A2_REFLECT_STRONG_CONTRIB      (reflection)
  -> BRIDGE_2_3                     (bridge)
  -> A3_OPEN                        (question)
  -> A3_D_OPEN                      (decision)
  -> A3_Q1_OTHER                    (question)
  -> A3_D_Q1_O                      (decision)
  -> A3_Q2_OTHER                    (question)
  -> A3_D_Q2_O                      (decision)
  -> A3_REFLECT_STRONG_OTHER        (reflection)
  -> SUMMARY                        (summary)
  -> END                            (end)

  Axis Signals:
    Axis 1 (Locus):             internal  | signals: {'internal': 2, 'external': 0}
    Axis 2 (Orientation):   contribution  | signals: {'contribution': 2, 'entitlement': 0}
    Axis 3 (Radius):               other  | signals: {'other': 2, 'mid': 0, 'self': 0}
  Result: REACHED END

============================================================
  Both personas completed successfully.
============================================================
```

---

## ✅ Tree Validation

```bash
# Run from the tree/ directory
python validator.py
```

### Validator Output

```
Checking required fields...
  All nodes have all required fields.
Checking targets...
  All targets are valid.
Checking parentIds...
  All parentIds are valid.
Counting nodes by type...
  bridge: 2
  decision: 20
  end: 1
  question: 20
  reflection: 12
  start: 1
  summary: 1
  TOTAL: 57 nodes
Validation complete. Tree is healthy.
```

---

## 🌿 Tree Architecture

The tree follows a **funnel-then-fork** structure:

```
START
  └─► Axis 1: Locus of Control (2–3 questions + decision nodes)
        └─► Bridge 1→2
              └─► Axis 2: Orientation (2–3 questions + decision nodes)
                    └─► Bridge 2→3
                          └─► Axis 3: Radius of Concern (2–3 questions + decision nodes)
                                └─► SUMMARY (dynamically composed)
                                      └─► END
```

**Node type breakdown:**

| Node Type | Count | Role |
|-----------|-------|------|
| `start` | 1 | Entry point |
| `question` | 20 | User-facing prompts with selectable options |
| `decision` | 20 | Invisible routing logic — reads signals from prior answers |
| `reflection` | 12 | Feedback nodes — shown based on path taken |
| `bridge` | 2 | Narrative transitions between axes |
| `summary` | 1 | Dynamically composed using axis signal tallies |
| `end` | 1 | Session close |
| **Total** | **57** | |

Every path through the tree:
- Visits exactly **1 start, 1 summary, 1 end**
- Passes through **5–6 questions** and **5–6 decisions**
- Surfaces **3 reflections** and **2 bridges**
- Path length: **~14–18 nodes** depending on answers

---

## 👤 Test Personas

Two contrasting personas were used to validate the full range of the tree:

### Persona 1 — Rohan, 24, Junior Data Analyst
> Overworked, feeling unseen, burned out after a chaotic week.

- **Axis 1:** External locus — *"I waited for someone to step in and help"*
- **Axis 2:** Entitlement — *"Whether I got credit for what I contributed"*
- **Axis 3:** Self-centric — *"Mostly mine — it was my problem and my stress"*
- **Path:** `START → A1_OPEN → ... → A1_REFLECT_STRONG_EXT → BRIDGE_1_2 → ... → A2_REFLECT_STRONG_ENTITLE → BRIDGE_2_3 → ... → A3_REFLECT_STRONG_SELF → SUMMARY → END`

### Persona 2 — Priya, 27, Senior Business Analyst
> High performer, team-first mindset, genuinely good day.

- **Axis 1:** Internal locus — *"I made a call anyway, even without full information"*
- **Axis 2:** Contribution — *"Whether the other person got what they needed"*
- **Axis 3:** Other-centric — *"The person at the end of the line — the customer, the student, the user"*
- **Path:** `START → A1_OPEN → ... → A1_REFLECT_STRONG_INT → BRIDGE_1_2 → ... → A2_REFLECT_STRONG_CONTRIB → BRIDGE_2_3 → ... → A3_REFLECT_STRONG_OTHER → SUMMARY → END`

Full session transcripts for both personas are in [`transcripts/`](./transcripts/).

---

## 📐 Design Principles

1. **No "correct" answer** — Every option set was written so that all choices feel genuinely plausible. The hardest part of the design was avoiding options that are obviously coded (e.g. *"I blamed others"* vs *"I took responsibility"*).

2. **Judgment-free branching** — Decision nodes are invisible to the user. They never see "you chose the external locus path." The tree asks *different questions* based on context, not labels.

3. **Compression over completeness** — Each axis could have 10+ questions. The tree compresses to 2–3 per axis to respect an end-of-day employee's energy. Questions were chosen where the *options themselves* surface the axis signal.

4. **Deterministic, no LLM at runtime** — The agent reads a JSON tree and follows links. All branching is a dictionary lookup. This makes the tool fast, offline, auditable, and reproducible.

---

## 🔭 What I'd Improve With More Time

- **Session history** — Reference patterns across days: *"This is the third time this week you've rated the day as stormy."*
- **Axis interconnection in questions** — Make Axis 2's opening more directly reference the Axis 1 signal
- **Deeper Axis 3 branching** — Distinguish interpersonal radius (colleagues) from systemic radius (organization, users, society)
- **Web UI** — A simple React interface with animated transitions to lower the friction for daily use

---

## 📚 Academic Sources

| Author | Work | Year |
|--------|------|------|
| Rotter, J. B. | *Social Learning and Clinical Psychology* | 1954 |
| Dweck, C. S. | *Mindset: The New Psychology of Success* | 2006 |
| Organ, D. W. | *Organizational Citizenship Behavior* | 1988 |
| Campbell, W. K. et al. | Psychological entitlement: Interpersonal consequences... | 2004 |
| Maslow, A. H. | Various meanings of transcendence, *Journal of Transpersonal Psychology* | 1969 |
| Batson, C. D. | *Altruism in Humans* | 2011 |

Full rationale in [`write-up.md`](./write-up.md).

---

## 📄 License

MIT — use freely, attribution appreciated.

---

*Built for the DT Fellowship — Part A submission.*
