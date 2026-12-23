---
AreaType:
  - Business & Career
Cluster:
  - Business
  - Systems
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
  - "[[📖 Graham on maker and manager time]]"
West_Similar_Files:
  - "[[💎 The first hour of the day decides who owns the rest]]"
  - "[[💎 Working memory holds a handful of things so the list must hold the rest]]"
Center_Mechanism: Making needs the problem **loaded into working memory**, which takes most of an hour and is lost at the first interruption. Managing needs no loading. So the same thirty-minute meeting is cheap on a manager's day and costs a half day on a maker's.
East_Opposite_Files:
  - "[[💎 Local efficiency can lower the output of the whole]]"
South_Downstream_Files:
  - "[[📜 No meetings on Monday and Friday mornings]]"
  - "[[🧩 Maker and manager time]]"
Last Opened: 2025-11-02
Implications: I sort work by its unit before I schedule it. **Hours go to office days, half days go to Monday and Friday.** When someone asks for a slot on a protected morning I offer Tuesday first, and give way if they are blocked. An unblocked colleague is worth more than my paragraph.
Source:
  - "[[📖 Graham on maker and manager time]]"
North_Upstream: "Graham's essay gave me the two schedules and the observation that one meeting can sink an afternoon: [[📖 Graham on maker and manager time]]. What I added is that one person can keep both, if the days are kept apart."
West_Similar: "[[💎 The first hour of the day decides who owns the rest]] protects one hour for the same reason this protects four. [[💎 Working memory holds a handful of things so the list must hold the rest]] explains what is being protected: a very small hold."
East_Opposite: "[[💎 Local efficiency can lower the output of the whole]] is the uncomfortable neighbour. My protected morning is a local efficiency. If Sam or an engineer waits until noon for an answer only I can give, I have made my own output look good by lengthening somebody else's queue."
South_Downstream: "The rule itself is [[📜 No meetings on Monday and Friday mornings]]. The taught version, without my opinions, is [[🧩 Maker and manager time]]."
Action_Items:
  - text: Block Monday and Friday mornings in the calendar
    completed: true
  - text: Offer Tuesday first when asked for a protected slot
    completed: true
  - text: At the quarterly review, count mornings that produced something, not mornings without meetings
    completed: false
syl-icon: 🧱
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-18
updated: 2025-06-29
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Some work comes in hours and some comes in half days, and a calendar that treats them alike will destroy the second kind without anyone noticing.
>
> Managing is made of hours. A one-to-one, a decision, an unblocking: each fits a slot, and a day of eight of them is a good day. Making is different. A spec, a newsletter draft or an analysis needs the problem loaded into my head first, and loading takes most of an hour. A meeting at 10:30 does not cost thirty minutes of a making morning. It costs the morning, because nothing worth starting fits on either side of it.
>
> The part I had to work out for myself is that **I am both, on different days**. Tuesday to Thursday at Quay House I am a manager of hours, and should be: that is when the team needs answers. Monday and Friday mornings at home I am a maker. The mistake of 2024 was mixing them, and then wondering why the roadmap document took three weeks.
>
> So from 20 January those two mornings are blocked. They have held about seven times in ten. Each breach was a single meeting that looked harmless in the invitation.
>
> This connects to [[💎 The first hour of the day decides who owns the rest]], which is the same idea at the scale of one hour, and to [[💎 Working memory holds a handful of things so the list must hold the rest]]: the loading time exists because I can only hold a few things at once, and a meeting empties the hold.
>
> **Where I might be wrong.** The seven-in-ten figure flatters me. I count a morning as held when there was no meeting, not when I made something. Some held mornings went to the inbox with the door shut.
>
> It may also be that I need half days because I am slow to load, and that someone with better notes could make things in ninety minutes. If that is true, the fix is the note, not the calendar.

```sylvics-view
EntityDashboardHero | {section: 1}
```
