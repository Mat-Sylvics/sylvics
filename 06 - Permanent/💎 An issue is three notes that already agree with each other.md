---
AreaType:
  - Business & Career
Cluster:
  - Communication
  - Knowledge
Topics:
  - Literature
  - Productivity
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
  - "[[📖 Matuschak on evergreen notes]]"
West_Similar_Files:
  - "[[💎 An idea is found by what it connects to and not by where it is filed]]"
  - "[[💎 Standardising the boring part is what frees the interesting part]]"
Center_Mechanism: Writing an essay from nothing means **finding the idea and expressing it at once**. Permanent notes separate the two. Each note settles one claim on a calm day, and the links between them hold the argument, so the draft only has to arrange what is already decided.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🧭 Newsletter issue from three notes]]"
  - "[[📂 Slack in the System - 2025 issues]]"
Last Opened: 2025-12-18
Implications: I pick the next issue by looking for **a cluster of three linked notes**, not by asking what I feel like writing about. If no cluster exists, the fortnight's job is to write the missing note, and the issue after that will be easy.
Source:
  - "[[📖 Matuschak on evergreen notes]]"
North_Upstream: "[[📖 Matuschak on evergreen notes]]: notes that are small, claim-shaped and linked accumulate into writing, where topic notes only accumulate."
West_Similar: "[[💎 An idea is found by what it connects to and not by where it is filed]]: the agreement between three notes lives in their links. [[💎 Standardising the boring part is what frees the interesting part]]: fixing the form of an issue is what leaves room for the story."
East_Opposite: A newsletter assembled from stock can go stale. Readers replied most to the late issue about the slip, which had no notes behind it, only a bad fortnight. Notes give reliability, and they do not always give life.
South_Downstream: "As a method, [[🧭 Newsletter issue from three notes]]. In practice, the pipeline in [[📂 Slack in the System - 2025 issues]]."
Action_Items:
  - text: Tag each drafted issue with the three notes it came from
    completed: true
  - text: Find one note that disagrees before sending to Noor
    completed: false
  - text: Check in December which issues had no notes behind them, and how they did
    completed: false
syl-icon: ✉️
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-11
updated: 2025-03-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> For fifteen months I wrote the newsletter the hard way. On a Sunday I chose a topic, and then I went looking for something to say about it. The looking took most of the fortnight.
>
> It got easier in March, and my writing had not improved. The issue had already been written, in pieces, before I sat down.
>
> An issue is about 900 words with one idea, one story from work and one question. If the idea already exists as a permanent note, the idea is done. If the story is the example in a second note and the question is the unresolved bit of a third, the draft becomes an assembly job. What is left is the part I am good at: sequence, tone, the opening.
>
> **The condition is that the notes already agree.** Three notes on one theme are not enough. Three notes that lean on each other, where one supplies the reason for the next, already contain an argument. I do not have to build the bridge on the Wednesday night. It was built when I linked them.
>
> The proof was the issue I wrote two days after the launch, on almost no sleep. It was 400 words and came together in an evening, because the notes behind it had been written while the thing was happening. In February, with no notes and a blank page, I missed a Thursday for the first time since 2023.
>
> It breaks down when the notes agree too well. Three notes that all say the same thing produce a sermon. The best issues have had one note that pushes back. And some of the most-read ones came from something that happened that week, with no notes behind them at all.
>
> **How this note changed**
>
> - *11 January 2025*: A hunch after issue 31, which came out of one note and a decision.
> - *16 March 2025*: Issue 35 written in an evening, two days after the launch. Now I think I know why it was possible.

```sylvics-view
EntityDashboardHero | {section: 1}
```
