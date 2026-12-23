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
  - "[[📖 James on habit]]"
West_Similar_Files:
  - "[[💎 One missed day does not break a habit]]"
  - "[[💎 The first hour of the day decides who owns the rest]]"
Center_Mechanism: A repeated action in a stable context becomes linked to that context, so the context comes to trigger the action without deliberation. Motivation varies from day to day; an event that already recurs does not. Anchoring to the event removes the daily decision.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🔹 Walk before screens]]"
  - "[[🧪 Walk first, write second]]"
  - "[[🔹 Write 300 words]]"
Last Opened: 2025-11-30
Implications: A new habit does not go on my list until I can finish the sentence **after I ___, I will ___**, with something in the first blank that already happens daily.
Source:
  - "[[📖 James on habit]]"
North_Upstream: "A chapter from 1890 on making the nervous system an ally: launch the habit firmly, and leave as little as possible to daily resolve."
West_Similar: "What to do when the cue fires and I still miss: [[💎 One missed day does not break a habit]]. The best cue I own is described in [[💎 The first hour of the day decides who owns the rest]]."
East_Opposite: A cue with no wish behind it is only a reminder, and I ignore reminders daily. Mobility has a perfectly good cue and I still skip it one day in four, because I do not much care.
South_Downstream: The walk as the keystone, the four-week experiment that showed it, and a writing habit that now leans on both.
Action_Items:
  - text: Shoes by the door, phone in the hall
    completed: true
  - text: Run four weeks of writing only after the walk
    completed: true
  - text: Find a cue for statistics practice that is not *some time on Thursday*
    completed: false
syl-icon: 🔔
Dashboard_Prefix: PERMANENT NOTE
created: 2025-02-26
updated: 2025-03-30
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> For years I treated habits as a question of wanting. If I wanted to write enough, I would write. The record says otherwise: my wanting is high on Sunday evening and absent at 06:15 on Wednesday, which is when the writing has to happen. Motivation is a weather system. **A cue is a fixture.**
>
> A habit forms when an action is tied to something that already happens, reliably, without my deciding. Not *in the morning*, which is a region, but *when I put the kettle down after the walk*, which is a moment. The more exact the cue, the less the act depends on how I feel, because the question *shall I?* never comes up. The old psychology says the same in sterner language: hand as much of daily life as possible to automatism, so that the mind is free for what needs it.
>
> The walk taught me this by accident. I walk the estuary loop before any screen, and the cue is the front door: the shoes are beside it and the phone is not. That one works. *Write 300 words* had no cue at all for a long time. It lived in my intentions, which is to say nowhere. From 24 February I spent four weeks writing only after the walk, and what surprised me was that the walk predicted the writing better than my sleep did. The writing had borrowed a cue.
>
> So when a habit fails I no longer ask whether I want it enough. I ask **what it is attached to**, and whether that thing really happens every day.
>
> The limit is that a cue only starts the act. It gets me to the table. It does not make the 300 words good, and a habit bolted to a cue that vanishes on holiday vanishes with it.

```sylvics-view
EntityDashboardHero | {section: 1}
```
