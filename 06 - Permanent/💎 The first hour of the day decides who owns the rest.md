---
AreaType:
  - Spirituality & Meaning
Cluster:
  - Personal Development
  - Psychology
Topics:
  - Productivity
  - Philosophy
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
  - "[[📖 Marcus Aurelius on the morning]]"
  - "[[📖 Graham on maker and manager time]]"
West_Similar_Files:
  - "[[💎 A habit needs a fixed cue more than it needs motivation]]"
  - "[[💎 Evenings are the only hours nobody is paying for]]"
Center_Mechanism: The first act of the day is taken with no context, so it becomes the **reference point**. Start in the inbox and every later hour is a reply; start with something chosen and the inbox is only the third thing that happened. The order does the work, not the length.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🔹 Walk before screens]]"
  - "[[🔹 Plan tomorrow's first task]]"
  - "[[🧪 No news before noon]]"
Last Opened: 2025-12-07
Implications: |-
  - The phone charges in the hall, so the first hour has nothing to compete with.
  - I plan **one thing** for the morning, on a card, the evening before.
  - When a morning has to go to work, I say so to myself as a decision. It stops being a habit that way.
Source:
  - "[[📖 Marcus Aurelius on the morning]]"
  - "[[📖 Graham on maker and manager time]]"
North_Upstream: "Marcus gets himself out of bed by asking what he was made for, which is an argument about who the morning belongs to. Graham supplies the mechanism: one early interruption prices the whole half day. [[📖 Marcus Aurelius on the morning]] and [[📖 Graham on maker and manager time]]."
West_Similar: "[[💎 A habit needs a fixed cue more than it needs motivation]] explains why the walk holds: it hangs on waking, not on mood. [[💎 Evenings are the only hours nobody is paying for]] is the same thought at the other end of the day."
East_Opposite: The best objection is that this is a privilege of people without small children or early shifts, and that a good day can be recovered from a bad first hour. I have recovered some. It costs more than the hour would have.
South_Downstream: "Three things follow, in order of age: [[🔹 Walk before screens]], the card written the night before in [[🔹 Plan tomorrow's first task]] so the first decision is already made, and from September [[🧪 No news before noon]]."
Action_Items:
  - text: Write tomorrow's first task before closing the laptop
    completed: true
  - text: Keep the inbox closed until the tram on office days
    completed: true
  - text: Count how many written days did not begin with the walk
    completed: false
syl-icon: 🌅
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-18
updated: 2025-09-21
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Whatever gets my first hour sets the terms for the hours after it. That is the whole claim, and I held out against it for years because it sounds like something printed on a mug.
>
> The reasoning is plain. At 06:15 I have no context and no defences. If the first thing I meet is the inbox, the day opens with other people's questions, and everything I do afterwards is an answer to one of them. If the first thing is the 2.1 km loop and then 300 words at the kitchen table, the day opens with something I chose, and the inbox arrives at 08:10 as one more item, not as the frame.
>
> **The order matters more than the amount.** Walk, then write, then the inbox. Reversed, the same three things produce a different day.
>
> My evidence is the week of 10 February. Four mornings began with the laptop, because the load test had failed and that felt like duty. I did not walk or write once, and by Thursday I could not have said what I thought about the slip until the memo forced me to at midnight.
>
> Where it breaks down: an hour is not always mine to give. On launch morning the first hour belonged to the rollback, correctly. And the claim says nothing about people whose best thinking comes late. It is a rule about ownership, not about dawn. It supports [[💎 A habit needs a fixed cue more than it needs motivation]], since the walk works because it is tied to waking, and it sits oddly beside [[💎 Evenings are the only hours nobody is paying for]]: one says the day is won early, the other that the only free hours are late. Both are true on a Tuesday.
>
> *Where it arrived: Estuary Park, second bench, in the dark.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
