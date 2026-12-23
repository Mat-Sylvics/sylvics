---
AreaType:
  - Recreation
Cluster:
  - Personal Development
  - Philosophy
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
  - "[[📖 Bennett on the evening hours]]"
West_Similar_Files:
  - "[[💎 The first hour of the day decides who owns the rest]]"
  - "[[💎 Time is the only thing I own that cannot be earned back]]"
Center_Mechanism: Employment, sleep and upkeep claim most of the day by obligation. The hours after work are the residue, and a residue goes to whatever is nearest unless it is given a purpose beforehand. Treating them as a small separate day makes the allocation a choice.
East_Opposite_Files:
  - "[[💎 Rest is part of the programme and not a reward for it]]"
South_Downstream_Files:
  - "[[🧠 My evenings are mine to spend on purpose]]"
  - "[[00. Statistics for Product Decisions I Hub]]"
  - "[[📂 Slack in the System - 2025 issues]]"
Last Opened: 2025-12-30
Implications: "I plan **two evenings a week and no more**: Tuesday for the course, one for the issue. The other three are unassigned on purpose, and I try not to count that as waste."
Source:
  - "[[📖 Bennett on the evening hours]]"
North_Upstream: A short book from 1908 that treats the evening as a day inside the day and asks for ninety minutes of it, three times a week.
West_Similar: "The other hour I own is the first: [[💎 The first hour of the day decides who owns the rest]]. Why any of this matters is [[💎 Time is the only thing I own that cannot be earned back]]."
East_Opposite: "An evening spent on purpose is still an evening spent. [[💎 Rest is part of the programme and not a reward for it]] would say the strip's first duty is recovery, and July suggested it has a point."
South_Downstream: A belief with its counter-argument, a Tuesday course, and a year of fortnightly issues.
Action_Items:
  - text: Enrol in the spring statistics module
    completed: true
  - text: Block Tuesday evenings from 21 January
    completed: true
  - text: Keep three evenings a week unassigned
    completed: false
syl-icon: 🌆
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-05
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Count the hours of a working day and most are already sold. Halden has bought eight or nine. Sleep takes seven and a half and is not negotiable. Trams, dinner and the washing account for most of what is left. What remains is a strip between about half past seven and half past ten: three hours, five evenings a week. **They are the only hours in the day that nobody is paying for**, which makes them the only ones in which I decide what I am for.
>
> It is an old observation that most people treat this strip as the leftover of the working day, a margin to recover in, when it could be a second and smaller day with a purpose of its own. The claim was never that every evening must be improved. It was that an hour and a half on a few evenings a week, given to one thing deliberately, adds up to a different life, and that the tiredness I feel at seven is more often boredom than exhaustion.
>
> Both things I most wanted from this year live there. The statistics course is Tuesday, 18:30 to 21:00, with the tray-bake in the oven at 17:15 so that it can happen at all. The newsletter starts in the mornings and is finished in the evenings. Neither would survive being described as something I do *when I have time*, because that time does not exist. It has to be taken from the strip, on purpose, and something else has to lose.
>
> The arithmetic is modest. Fifteen hours a week, of which I can honestly spend six or seven deliberately before I start borrowing from sleep.
>
> And the opposite is true as well. A tired person needs evenings with nothing in them. If every free hour is assigned, I have only sold them to a second employer who happens to be me.

```sylvics-view
EntityDashboardHero | {section: 1}
```
