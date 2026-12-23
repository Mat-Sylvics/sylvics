---
Cluster:
  - Systems
  - Strategy
Topics:
  - Business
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
  - "[[📖 Meadows on leverage points]]"
West_Similar_Files:
  - "[[💎 The structure of a system explains more than the people in it]]"
  - "[[💎 I can listen to a system but I cannot control it]]"
Center_Mechanism: Parameters adjust the size of flows inside a fixed set of loops. The loops themselves, the information that feeds them and the goal they serve decide how the system responds. Changing a number leaves the response intact.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🧭 Leverage points as a ladder]]"
  - "[[📜 One roadmap for the merged team, not two]]"
Last Opened: 2025-10-19
Implications: When someone proposes a number, I ask **which rung it is on**. If the answer is *a dial*, I ask what would have to be true higher up for the dial to move on its own, and I spend my argument there.
Source:
  - "[[📖 Meadows on leverage points]]"
North_Upstream: "The list of places to intervene, read from the bottom: constants and numbers last, information flows, rules and goals far above them."
West_Similar: "[[💎 The structure of a system explains more than the people in it]] is why the dial disappoints. [[💎 I can listen to a system but I cannot control it]] is the caution about pushing even at the high rungs."
East_Opposite: Dials are the only lever most people are handed. A product manager can move a date on Tuesday; she cannot move a company's goal. A weak lever within reach beats a strong one that is not.
South_Downstream: My four-rung compression of the list, and the decision to run the merged team from a single ordered roadmap.
Action_Items:
  - text: Sort the retro's five changes by rung
    completed: true
  - text: Name the rung in every proposal I write this quarter
    completed: false
syl-icon: 🎚️
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-26
updated: 2025-08-10
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Most of what an organisation calls a decision is the turning of a dial. A date moves, a budget grows, a target goes from ninety to ninety-five. Dials are easy to reach and visible to everyone, which is why we reach for them. They are also the weakest way to change how a system behaves, because **the system that produced the old number is still there**, and it will produce the new number's problems with the same reliability.
>
> Above the dials sit things that are harder to see and far stronger: who gets what information and when, what the rules reward, and what the whole arrangement is for. Change one of those and the dials tend to move by themselves.
>
> The slipped launch is my example in both directions. Moving the date from 18 February to 11 March was a parameter change, and it was necessary. It bought three weeks. It did not explain why we had been surprised. What would have prevented the surprise was an information flow: a test at full volume, early enough to change the decision. Nobody would have needed to be braver.
>
> After the reorg Greta proposed two lanes on the roadmap, one for each old team, with a ratio between them. A ratio is a dial, and we would have argued about it every quarter. We chose one list with one order, which is a change of goal: it says the merged team is for one thing.
>
> I keep this at *developing* because dials sometimes do the job. A parameter near a threshold can tip a system, and now and then a date really is the whole problem.
>
> **How this note changed**
>
> - *26 January 2025*: First version, from the essay. All theory, no example.
> - *23 March 2025*: Added the slip as a dial that was needed and not sufficient.
> - *10 August 2025*: Added the two-lane proposal after the merged roadmap was published.

```sylvics-view
EntityDashboardHero | {section: 1}
```
