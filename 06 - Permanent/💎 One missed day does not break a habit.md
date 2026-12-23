---
AreaType:
  - Personal Growth
Cluster:
  - Psychology
  - Personal Development
Topics:
- Productivity
Status: 🌳 Mature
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
  - "[[📖 Lally on how long a habit takes]]"
West_Similar_Files:
  - "[[💎 A habit needs a fixed cue more than it needs motivation]]"
  - "[[💎 A habit takes months and not three weeks]]"
Center_Mechanism: "Habit strength builds as a curve that flattens over many repetitions. One omission removes one repetition out of dozens and leaves the curve where it was. What ends habits is the response to the omission: an all-or-nothing rule converts a lapse into a reason to quit."
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 44 - The fortnight I did not write]]"
  - "[[🧩 Minimum viable habit]]"
  - "[[📜 Skip the 17 July issue]]"
Last Opened: 2025-10-19
Implications: |-
  - Every habit of mine has a **bad-day version** written on its note.
  - After a miss I do not make it up. I do the ordinary amount the next day.
  - After two, I stop and decide, in writing, whether this habit is still mine.

  **Still open.** Is there a number of misses per month above which a habit is no longer forming, only being remembered? I suspect yes, and that I would rather not know it.
Source:
  - "[[📖 Lally on how long a habit takes]]"
North_Upstream: The study in which a single missed day did not derail the formation curve.
West_Similar: "The cue is still there the morning after: [[💎 A habit needs a fixed cue more than it needs motivation]]. And the whole thing is slower than promised: [[💎 A habit takes months and not three weeks]]."
East_Opposite: "The strict rule has one great merit: it needs no judgment. *Never miss* cannot be bargained with at 06:15. *A miss is noise* can, and I am a skilled bargainer at that hour."
South_Downstream: The issue after the skipped one, my term for the version that fits a bad day, and the decision to skip, which I took on purpose.
Action_Items:
  - text: Write a one-line minimum on each habit note
    completed: true
  - text: Restart the walk and the writing after the slip week
    completed: true
  - text: Count how often a single miss became a run this year
    completed: false
syl-icon: 🩹
Dashboard_Prefix: PERMANENT NOTE
created: 2025-03-02
updated: 2025-08-03
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> The stern advice is never to allow an exception until a new habit is rooted, on the grounds that each lapse undoes more than many repetitions can wind back up. I believed this for years and it did me harm, because it makes the first miss catastrophic. If one lapse ruins everything, then after one lapse there is nothing left to protect, and the sensible response is to stop. **The rule that forbids missing is the rule that turns one miss into ten.**
>
> The measurements say something milder. When people's habits were tracked day by day, a single missed day made no visible dent in how automatic the behaviour eventually became. The curve carried on. A miss is noise.
>
> Two misses in a row are different, and the difference is not statistical. One miss happens to me: a late tram, a bad night, a launch. A second, on a day when I could have done the thing, is a choice, and it is the first act of a different habit. So the rule I keep is short: **a miss is noise, two misses are a decision, and I would like to be present when I make it.**
>
> February tested this. In the week of the slip there were no walks and no writing. Under the old rule that was the end of both. Under this one the only question was whether to start again, and on the 21st I did. In July I skipped an issue of the newsletter on purpose, decided the night before, and said so to readers in the next one. That was a decision too, taken as one.
>
> What makes it workable is a version small enough for a bad day. One sentence counts as writing. The chain is kept by the minimum, not by the ideal.
>
> **Where I might be wrong.** Leniency is how habits die slowly. *It is only noise* can be said forty times, and my writing habit sits at about three days in five, which may be this note at work.
>
> The study tracked simple acts over a few months and single missed days. It says nothing about a missed fortnight, and I have stretched it to cover one.

```sylvics-view
EntityDashboardHero | {section: 1}
```
