---
AreaType:
  - Relationships & Social
Cluster:
  - Sociology
  - Relationships
Topics:
  - Society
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
  - "[[📖 Granovetter on weak ties]]"
West_Similar_Files: []
Center_Mechanism: Close ties share my sources, so their information is **mostly a copy of mine**.
East_Opposite_Files: []
South_Downstream_Files: []
Last Opened: 2025-11-27
Implications: ""
Source:
  - "[[📖 Granovetter on weak ties]]"
North_Upstream: "[[📖 Granovetter on weak ties]]: bridges between groups are nearly always weak ties, and that is where new information travels."
West_Similar: ""
East_Opposite: ""
South_Downstream: ""
Action_Items: []
syl-icon: 🌉
Dashboard_Prefix: PERMANENT NOTE
created: 2025-08-10
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> The people closest to me know what I know. We read the same things, sit in the same meetings and hear the same rumours on the same day. Anything new has to come from further out.
>
> That is the idea, and it runs against instinct. Close friends will do the most for me, but they are the worst source of news, because their world overlaps almost completely with mine. An acquaintance stands in a different room. What she passes on, I could not have heard any other way.
>
> Three things this year fit, which is why it is a seed and not yet a claim I would defend.
>
> - In June a writer I had exchanged a few messages with recommended an issue, and 310 readers arrived in four days. Noor, who reads every draft, could not have done that. Her friends already subscribe.
> - [[Anouk Visser]] left Halden in 2023 and we talk a few times a year. Her view of the industry is the only one I get from outside the building.
> - In October a committee met to decide my promotion, and I was not in the room. **Most of the people in it knew my work second-hand.** The case was read by weak ties, and I had spent three years cultivating only strong ones.
>
> The third is the one that stings. I had assumed good work travels on its own. In fact it goes as far as the people who have seen it and stops there.
>
> What I have not worked out is how to act on this without becoming someone I would avoid at a conference. It may break down exactly there: a tie kept up for its usefulness may stop carrying anything worth hearing. It also says nothing about what matters most. News is not help, and on a bad week it is the strong ties who turn up.

```sylvics-view
EntityDashboardHero | {section: 1}
```
