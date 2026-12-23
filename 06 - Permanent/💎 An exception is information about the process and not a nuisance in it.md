---
AreaType:
  - Business & Career
Cluster:
  - Systems
  - Technology
Topics:
- Design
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
  - "[[📖 Ohno on waste and pull]]"
  - "[[📖 Levinson on the container]]"
West_Similar_Files:
  - "[[💎 Pull beats push when the downstream step knows more]]"
  - "[[💎 Reality has more detail than any plan can hold]]"
Center_Mechanism: A process embodies assumptions about the world. An exception occurs exactly where an assumption fails, so it carries more information per event than any routine case. Suppressing it removes the only signal that the assumption is wrong.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 36 - Exceptions are the product talking]]"
  - "[[📂 Exceptions Inbox general availability]]"
  - "[[🧩 Exception budget]]"
Last Opened: 2025-12-21
Implications: |-
  - I read the week's exceptions **as a set** before I read any one of them.
  - A feature that only helps people dismiss alerts faster is, to me, a feature for forgetting.
  - In my own week: the task I keep moving is telling me something about the plan, and I try to hear it before the third move.
Source:
  - "[[📖 Ohno on waste and pull]]"
  - "[[📖 Levinson on the container]]"
North_Upstream: Stopping the line to ask why, and a history of the box in which standardisation is what makes the odd case visible.
West_Similar: "[[💎 Pull beats push when the downstream step knows more]] is about who should receive the signal. [[💎 Reality has more detail than any plan can hold]] is about why the signals never stop coming."
East_Opposite: To the dispatcher at 08:50 it **is** a nuisance, and telling her it is information does not shorten her list. A view that is right for the product owner can be insulting to the person doing the work.
South_Downstream: The issue a reader in Izmir answered at length, the product itself, and my term for how many exceptions one person can meaningfully handle in a shift.
Action_Items:
  - text: Group the pilot's exceptions by cause before counting them
    completed: true
  - text: Write the exception budget into the launch retro notes
    completed: true
  - text: Review which alerts dispatchers dismiss unread
    completed: false
syl-icon: 🚨
Dashboard_Prefix: PERMANENT NOTE
created: 2025-03-21
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> When a shipment is late, a document is missing or a driver is at the wrong gate, the instinct is to make the alert go away. Clear it, close it, get back to the plan. I think this instinct throws away the most valuable data a process produces. **An exception is the process reporting, accurately, where it does not match the world.** The plan is a claim. The exception is the evidence against it.
>
> A production line that stops when something is wrong looks, on the day, less efficient than one that keeps running. Over a year it is the opposite, because every stop was a question asked while the answer could still be found. The container is the other half of the argument. Once nearly everything travels the same way in the same box, whatever does not fit stands out. Standard work is what makes a deviation legible.
>
> This is the claim the Exceptions Inbox is built on, and the pilot tested it on me. A dispatcher at our pilot customer had 214 open exceptions before nine on a Tuesday. Treated as nuisances, that is 214 things to click away. Treated as information it says something else: that most of them are a few causes seen many times, and that no person can read 214 messages and learn anything. The list was honest and useless.
>
> So the design question changed, from *how do we show every exception* to *what is this set of exceptions telling the dispatcher about today*.
>
> I first met the idea in 2013, in a spreadsheet of late vans: **the interesting thing is always the exception.**
>
> **Where I might be wrong.** Not every exception is a message. Some are plain noise, and a product that treats each one as meaningful rebuilds the alarm fatigue it was meant to remove. I need a rate of how often this happens anyway before I call anything a signal.
>
> And sometimes the plan is right and the world is briefly wrong. A storm is not feedback on the timetable.

```sylvics-view
EntityDashboardHero | {section: 1}
```
