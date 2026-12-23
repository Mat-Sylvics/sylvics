---
Cluster:
  - Systems
  - Psychology
Topics:
- Science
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
  - "[[📖 Meadows on stocks, flows and delays]]"
  - "[[📖 Forrester on amplification in supply chains]]"
West_Similar_Files:
  - "[[💎 Demand swings grow as they travel away from the customer]]"
  - "[[💎 I can listen to a system but I cannot control it]]"
Center_Mechanism: A delayed response hides the link between cause and effect. The actor sees no result, repeats or strengthens the action, and the delayed results then arrive stacked. Oscillation follows from the delay alone, with no error of judgment anywhere.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 32 - Delay is not disagreement]]"
  - "[[🧠 My body is a slow system with long delays]]"
  - "[[🦾 Finger pulley return protocol]]"
Last Opened: 2025-11-09
Implications: I write the **expected delay next to the change** when I make it, so that silence in week two is not read as failure. In reviews I ask what the person knew *on the day*, not what we know now.
Source:
  - "[[📖 Meadows on stocks, flows and delays]]"
  - "[[📖 Forrester on amplification in supply chains]]"
North_Upstream: Delays in feedback loops, and the finding that ordering rules plus delays are enough to make a calm supply chain swing.
West_Similar: "The same lag, compounded along a chain, in [[💎 Demand swings grow as they travel away from the customer]]. The same humility in [[💎 I can listen to a system but I cannot control it]]."
East_Opposite: "*Give it time* has protected a great many bad ideas. Waiting needs a date after which the absence of an effect counts as evidence, or patience becomes a way of never being wrong."
South_Downstream: An issue about reading lateness as hostility, a belief about my own body, and a recovery plan that moves by the calendar and not by feel.
Action_Items:
  - text: Note the expected delay beside every change in the release notes
    completed: true
  - text: Load the finger by Ilse's schedule, not by how it feels
    completed: true
  - text: "Ask of the next odd reaction: what reached them late?"
    completed: false
syl-icon: ⏳
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-20
updated: 2025-09-14
demo: true
AreaType:
  - Home & Environment
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> When the effect of an action arrives late, the natural reading of the gap is that the action did not work. So I act again, harder. Then both doses land together, and a reasonable correction becomes an overshoot. Nobody in this story was foolish. **Each move was sensible given what could be seen at the time.** The delay is what made the sum of them wrong.
>
> The shower is the household version: turn the tap, feel nothing, turn it further, get scalded. The work versions are slower and therefore harder to recognise. A new hire becomes useful in months, so the team that hired in a crisis is overstaffed after it. A launch changes support volume a fortnight later, when the people who would have connected the two have moved on. A training course changes behaviour a quarter after the survey that judged it.
>
> My clearest lesson was my left ring finger. After the pulley strain in March, the tissue answered each week's loading about six weeks later. Every time it felt fine I wanted to add weight, and *feeling fine* was a report on what I had done a month and a half before. The protocol worked because it ignored how the finger felt today and moved on a schedule.
>
> Two rules came out of it. **Before judging a correction, ask how long this system takes to answer**, and wait at least that long. The second is harder: when a colleague's reaction looks wrong, check whether they are replying to something that reached them late. What reads as disagreement is often an old message.

```sylvics-view
EntityDashboardHero | {section: 1}
```
