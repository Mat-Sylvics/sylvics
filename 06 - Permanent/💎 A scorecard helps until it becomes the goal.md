---
AreaType:
  - Business & Career
Cluster:
  - Psychology
  - Business
Topics:
  - Psychology
  - Business
Status: 🌰 Seed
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
  - "[[📖 Franklin on the thirteen virtues]]"
West_Similar_Files: []
Center_Mechanism: A score works by making something visible. It fails once the scored person finds it **cheaper to move the number than the thing**.
East_Opposite_Files: []
South_Downstream_Files: []
Last Opened: 2025-11-09
Implications: ""
Source:
  - "[[📖 Franklin on the thirteen virtues]]"
North_Upstream: "[[📖 Franklin on the thirteen virtues]]: the book of marks, and his own admission that the page never came out clean."
West_Similar: ""
East_Opposite: ""
South_Downstream: ""
Action_Items: []
syl-icon: 📋
Dashboard_Prefix: PERMANENT NOTE
created: 2025-06-22
updated: 2025-11-09
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A scorecard makes a behaviour visible, and for a while visibility is all I need. Then, quietly, I start working for the mark.
>
> Franklin ruled a little book with a column for each day and a row for each virtue, and by his own account never arrived at the clean page. What strikes me is that he kept the book long after he knew that. The marks had become their own activity.
>
> I have three scorecards and the same drift in each.
>
> - **Franklin's chart**, borrowed for three weeks in June. I stopped, and the experiment note says why.
> - **The habit tracker.** The minimum version of the writing habit is one sentence. It exists so that a bad day still counts, which is right. It has also produced sentences written at 22:50 for no reader, to keep a box from staying empty.
> - **Carrier scores**, the one that is not about me. A carrier scored on on-time delivery will learn what counts as on time.
>
> The turn comes at the same point every time: when the person being scored can move the number more cheaply than they can move the thing it stands for.
>
> This is still a seed because I only have the warning and no rule. I do not know how to tell, from inside, a tracker that is helping from one I am serving. A candidate test: would I do it today if it could not be recorded? It belongs beside [[💎 Extreme results drift back toward the average on their own]], since one bad month on a scorecard is mostly noise, and [[💎 An interval is more honest than a point]], since a score shown as a single number hides how unsure it is.

```sylvics-view
EntityDashboardHero | {section: 1}
```
