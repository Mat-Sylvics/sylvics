---
AreaType:
  - Business & Career
Cluster:
  - Systems
  - History
Topics:
- Design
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
  - "[[📖 Levinson on the container]]"
  - "[[📖 Nosrat on the four elements]]"
West_Similar_Files:
  - "[[💎 Changing a parameter is the weakest way to change a system]]"
  - "[[💎 An issue is three notes that already agree with each other]]"
Center_Mechanism: Attention is limited. Every choice that is settled once stops consuming it, and a shared standard lets separate parties build on each other without negotiating. The freedom appears one layer above the thing that was fixed.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 40 - A box that changed the map]]"
  - "[[📜 Keep the newsletter on Quillstack]]"
Last Opened: 2025-11-23
Implications: |-
  Before I customise anything I ask whether the variation is **ever the point**. For the note template, the issue format and the weeknight dinners the answer is no, so they are fixed and I spend the attention elsewhere.

  *Tested on: this vault, all year.*
Source:
  - "[[📖 Levinson on the container]]"
  - "[[📖 Nosrat on the four elements]]"
North_Upstream: A history of the box, where the economics came from everything around it being standard, and a cookbook whose four elements are a frame for improvising.
West_Similar: "A standard is a rule, which sits higher than a dial in [[💎 Changing a parameter is the weakest way to change a system]]. The fixed issue format is what lets [[💎 An issue is three notes that already agree with each other]] work."
East_Opposite: Standards are set by whoever is powerful at the time and outlive their reasons. The container suited the big ports and emptied the small ones. Someone always pays for the box.
South_Downstream: The issue that sent itself while I was away, and the decision not to move the newsletter to its own domain.
Action_Items:
  - text: Freeze the note template and the issue format for the rest of the year
    completed: true
  - text: Fix four weeknight dinners and stop deciding them on the day
    completed: true
  - text: List what at work varies for no reason, starting with the release note
    completed: false
syl-icon: 📦
Dashboard_Prefix: PERMANENT NOTE
created: 2025-05-25
updated: 2025-09-07
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> The shipping container is a dull object: a steel box of agreed dimensions with agreed corner fittings. Its dullness is the point. Because every crane, ship, lorry and railway wagon could assume the same box, nobody had to think about the box again, and the thinking went into routes, ports and what to make where. **Agreement on the boring part is what released the interesting part.**
>
> I read that history in Lisbon in May, in sight of a container terminal, and recognised it from my own kitchen. For years I salted by guesswork and cooked by recipe. Learning a small fixed frame for what makes food taste right did not make my cooking more rigid. It let me stop following recipes, because the part that had to be right had become automatic. Six laminated cards hold the weeknight dinners for the same reason: Tuesday's decision is already made, so Tuesday's attention is free.
>
> The clearest case is this vault. I rebuilt my notes four times, and each rebuild began when a piece of writing got hard. The structure was the interesting part to me, which meant the writing never was. This year the template is fixed and not mine to change, and writing has stopped being the thing I avoid. Keeping the newsletter on its plain platform was the same decision made again.
>
> The test for what to standardise: **is variation here ever the point?** If not, fix it once and stop looking at it. If so, leave it free and protect it with everything fixed around it.
>
> The danger is standardising the wrong layer. A fixed box is liberating. A fixed route is a cage.

```sylvics-view
EntityDashboardHero | {section: 1}
```
