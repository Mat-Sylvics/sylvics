---
AreaType:
  - Personal Growth
Cluster:
  - Science
  - Psychology
Topics:
- Logic
Status: 🌱 Developing
sylvics-up: "[[💎 0. Permanent Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
  - preserve-scroll
Dashboard_Theme: Permanent
Header_Schema:
- color: '#06b6d4'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - 🌰 Seed
  - 🌱 Developing
  - 🌳 Mature
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🪐
  label: Cluster
  key: Cluster
  type: multi_select
  options:
  - Law
  - Politics
  - Economics
  - Business
  - Technology
  - Science
  - Philosophy
  - Religion
  - Psychology
  - Sociology
  - History
  - Education
  - Personal Development
  - Health
  - Relationships
  - Communication
  - Strategy
  - Systems
  - Culture
  - Knowledge
  formula: ''
  folder: ''
  hideZero: false
- color: '#a78bfa'
  icon: 🧭
  label: Life areas
  key: AreaType
  type: multi_select
  options:
  - Health
  - Relationships & Social
  - Business & Career
  - Finances
  - Home & Environment
  - Personal Growth
  - Recreation
  - Spirituality & Meaning
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Topics
  key: Topics
  type: multi_select
  options:
  - Productivity
  - Art
  - Literature
  - Society
  - Logic
  - Design
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🔗
  label: Connections
  key: Gravity
  type: formula
  options: []
  formula: "let inlinks = p.file?.inlinks?.length || 0;\nlet outlinks = p.file?.outlinks?.length || 0;\nlet score = inlinks + outlinks;\nlet color = \"#e5e7eb\";\nlet label = \"linked\";\nif (score < 2) { color = \"#ef4444\"; label = \"orphan\"; }\nelse if (score < 5) { color = \"#f59e0b\"; label = \"few links\"; }\nelse if (score >= 15) { label = \"hub\"; }\nelse if (score >= 10) { label = \"well linked\"; }\nlet html = `<div style=\"display: flex; flex-direction: column; align-items: center; justify-content: center; width: 100%; text-align: center; line-height: 1.1; margin-top: 4px;\">\n  <span style=\"font-size: 2.8em; font-weight: 900; color: ${color};\">${score}</span>\n  <span style=\"font-size: 0.55em; color: ${color}; opacity: 0.8; text-transform: uppercase; letter-spacing: 1px;\">${label}</span>\n</div>`;\nreturn { html, color };\n"
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📅
  label: Reviewed
  key: Last Opened
  type: date
  options: []
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
  - color: "#06b6d4"
    icon: 💎
    label: CORE ARGUMENT
    key: Synthesis
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🧱
    label: BUILT FROM
    key: Source
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🌍
    label: WHY IT MATTERS
    key: Implications
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🧭
    label: COMPASS
    key: ""
    type: compass
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🕸️
    label: CONNECTIONS
    key: ""
    type: neural_network
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
North_Upstream_Files:
  - "[[📖 Kahneman on two systems]]"
West_Similar_Files:
  - "[[💎 A number without its base rate is a story]]"
  - "[[💎 An interval is more honest than a point]]"
Center_Mechanism: An observed value is a stable component plus chance. Selecting cases because they are extreme selects for extreme chance, which is not carried into the next observation. The stable component remains, so the expected next value lies between the extreme and the mean.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📌 Write the fairness note on small carriers]]"
  - "[[📞 Gideon's objection]]"
  - "[[🏔️ On fairness in rankings]]"
Last Opened: 2025-12-14
Implications: |-
  - I do not praise or blame on **one extreme reading**, of a carrier, a colleague or a week of mine.
  - Any before-and-after claim at work now has to say what the *after* would have been untouched.
  - I read my weekly scores in runs of four.

  *Tested on: Scorecard prototype data.*
Source:
  - "[[📖 Kahneman on two systems]]"
North_Upstream: The chapter where this first appeared for me, with its flight instructors who concluded that praise harms and shouting helps.
West_Similar: "The average being drifted towards is the base rate in [[💎 A number without its base rate is a story]]. Showing how far chance alone could move a score is the job of [[💎 An interval is more honest than a point]]."
East_Opposite: Some extremes are real. A carrier can truly have got worse, and a manager who answers every bad month with *it will regress* will be right most of the time and badly wrong when it matters.
South_Downstream: The fairness note I owe on small carriers, the objection that prompted it, and a longer question about what a ranking owes the people in it.
Action_Items:
  - text: Find how many carriers in the prototype data have fewer than ten loads
    completed: true
  - text: Write the fairness note on small carriers
    completed: false
  - text: Chart my weekly scores as four-week averages
    completed: false
syl-icon: 🎢
Dashboard_Prefix: PERMANENT NOTE
created: 2025-09-16
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Any result is part signal and part luck. An extreme result is usually one where the luck ran strongly in one direction, and luck does not repeat on request. So the next measurement tends to sit closer to the average, **with no cause required**. Nothing happened. The dice were rolled again.
>
> This would be a curiosity if we did not respond to extremes. But extremes are exactly when we act, and whatever we did then gets the credit or the blame for a movement that was coming anyway.
>
> Three cases I keep.
>
> - **The carrier with one terrible month.** It is called in, warned and put on a plan. The next month is better, and the plan is declared a success. A carrier warned by nobody would probably have improved too, because a worst month is rarely followed by a worse one.
> - **The athlete on the magazine cover.** They get the cover after the best year of their career, and the following year is ordinary. People call it a curse. It is arithmetic.
> - **My own best week.** The last week of August scored 8.4, by a lake, on holiday. The week after scored 7.0, and I spent an evening wondering what I had done wrong. I had come home.
>
> The smaller the sample, the wilder the swings. A carrier with six loads can rank top or bottom on chance alone, which is what makes a naive scorecard unfair to small carriers in particular: they will fill both ends of the table and deserve neither.
>
> The check I use: **before explaining a change, ask what I would have expected had I done nothing.** If the answer is *about this*, I have no finding.
>
> **Where I might be wrong.** It assumes a fixed average to return to. If the carrier's real level is falling, last month's disaster is the new centre and *wait and see* is negligence.
>
> I also like this idea a little too much at the moment. It arrived in the first autumn lecture, I have applied it to everything since, and a tool that explains every change as no change is not far from one that explains nothing.

```sylvics-view
EntityDashboardHero | {section: 1}
```
