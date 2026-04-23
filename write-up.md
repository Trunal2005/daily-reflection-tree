# Write-up: Daily Reflection Tree — Design Rationale

*Assignment: DT Fellowship | Part A Write-Up | Max 2 pages*

---

## Why These Questions

The three axes given — Locus, Orientation, Radius — are not arbitrary psychological buckets. They map a progression: from *how I navigate* (agency), to *what I give* (contribution), to *who I include* (transcendence). My questions were designed to surface each axis honestly, without leading the employee toward a "correct" answer.

**Axis 1 — Locus of Control (Rotter, 1954)**  
Rotter's original scale asks people to choose between paired statements about whether outcomes are caused by their own behavior or external forces. The insight is that locus isn't binary — it's contextual. Someone can have strong internal locus about their career and external locus about their relationships. My opening question uses a weather metaphor precisely because it's emotionally neutral: "stormy" doesn't mean "your fault," it just means hard. This invites honest entry rather than defensive framing. The follow-up questions then ask what the employee *did* in that weather — which is where agency is actually revealed.

Carol Dweck's growth mindset research (2006) shaped my uncertainty question: *"What did you do when you didn't know what to do?"* This is the exact crucible where fixed vs. growth mindset becomes visible — not in success, but in the moment before the next attempt.

**Axis 2 — Contribution vs. Entitlement (Organ, 1988; Campbell et al., 2004)**  
Organizational Citizenship Behavior research shows that the most predictive team metric isn't individual performance — it's discretionary effort: doing things that aren't in your job description because they need doing. My questions probe this by asking not just what the employee *did*, but what they were *tracking* during interactions. The entitlement path deliberately avoids shaming: "You were tracking whether your contribution was seen. That's fair — recognition matters." This is because entitlement usually isn't selfishness; it's often the result of contribution that went unacknowledged. My design treats it as a signal, not a verdict.

**Axis 3 — Radius of Concern (Maslow, 1969; Batson, 2011)**  
Maslow's 1969 paper on self-transcendence — often omitted from his hierarchy in popular summaries — argues that the healthiest psychological state is one where the self is in service of something beyond it. Batson's perspective-taking research shows that the act of imagining another person's experience (not just sympathizing) changes behavior measurably. My questions on Axis 3 ask *whose experience was in view*, then *whether that awareness changed action*. The distinction between passive awareness ("I noticed someone was struggling") and active response ("I changed what I did because of it") is where Maslow's self-transcendence actually shows up.

---

## How I Designed the Branching — Trade-offs

The tree has a **funnel-then-fork structure**: an opening question narrows emotional context (was today hard or easy?), which routes to appropriately framed follow-ups, which then produce reflections calibrated to the employee's actual state.

Key trade-offs:

**1. Compression vs. Completeness**  
Each axis could theoretically have 10+ questions. I compressed to 2-3 per axis to respect an end-of-day employee's energy. The assignment's own hint — *"you'd click through to get it over with"* — shaped this. I chose questions where the *options themselves* do the work of surfacing the axis, rather than relying on many questions.

**2. Judgment-free branching**  
Decision nodes are invisible to the employee. They never see "you chose the external locus path." This was intentional — the tree branches to ask *different* questions based on emotional state, not to label the employee. Someone on the stormy/external path gets questions designed for their context; someone on the sunny/internal path gets questions that probe their specific edge.

**3. The "honest option" problem**  
The hardest design problem: writing 3-5 options where all feel genuinely possible, none feel like "the right answer," and yet each one maps to a distinct signal. The failure mode is options that are obviously coded ("I blamed others" vs. "I took responsibility"). I iterated significantly on phrasing — e.g., "I kept thinking about why things weren't set up better" instead of "I blamed the system," because the former is how people actually think about it.

---

## What I Would Improve With More Time

**1. Session history.** The tree currently treats each session as isolated. With history, the summary node could reference patterns: *"This is the third time this week you've rated the day as stormy."* This would make the tool genuinely useful as a longitudinal reflection instrument.

**2. Axis interconnection in questions.** The assignment hints that the axes should build on each other. My bridge nodes connect them narratively, but I'd want Axis 2's opening question to more directly reference the Axis 1 signal: *"You mentioned things felt out of your hands today. Now let's look at what you gave — because those two things are more connected than they seem."*

**3. More branching depth on Axis 3.** Radius of concern is the most nuanced axis and currently has the shallowest branching. A stronger version would have a 4th question that distinguishes between *interpersonal* radius (colleagues) and *systemic* radius (the organization, the user, society) — since Maslow's self-transcendence points toward the latter.

**4. Web UI.** The CLI agent works, but reflection at 9pm on a phone is more likely than a terminal. A simple React interface with animated transitions between nodes would lower the friction enough to actually make this a daily habit.

---

## Sources

- Rotter, J. B. (1954). *Social Learning and Clinical Psychology*. Prentice-Hall.
- Dweck, C. S. (2006). *Mindset: The New Psychology of Success*. Random House.
- Organ, D. W. (1988). *Organizational Citizenship Behavior*. Lexington Books.
- Campbell, W. K., et al. (2004). Psychological entitlement: Interpersonal consequences and validation of a self-report measure. *Journal of Personality Assessment, 83*(1).
- Maslow, A. H. (1969). Various meanings of transcendence. *Journal of Transpersonal Psychology, 1*(1).
- Batson, C. D. (2011). *Altruism in Humans*. Oxford University Press.
