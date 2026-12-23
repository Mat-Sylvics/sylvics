---
AreaType:
  - Business & Career
Cluster:
  - Science
  - Communication
  - History
Topics:
  - Science
  - History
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
  - "[[📖 Snow on the Broad Street pump]]"
  - "[[📖 Spiegelhalter on asking a question of data]]"
West_Similar_Files:
  - "[[💎 A chart is an argument and can be cross-examined]]"
  - "[[💎 A number without its base rate is a story]]"
Center_Mechanism: A single figure leaves the counterfactual to the listener's imagination. Setting two otherwise similar groups side by side supplies it, removes most rival explanations in advance, and lets the difference itself make the case.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[💡 Florence Nightingale drew polar-area diagrams of army deaths]]"
  - "[[☕ Scorecard prototype review]]"
Last Opened: 2025-12-02
Implications: Every result I present opens with **two groups and what makes them alike**. If I cannot name the comparison, I do not have a finding yet, only a number.
Source:
  - "[[📖 Snow on the Broad Street pump]]"
  - "[[📖 Spiegelhalter on asking a question of data]]"
North_Upstream: An 1855 study in which the comparison of water companies matters more than the famous map, and a modern account of framing the question before doing the arithmetic.
West_Similar: "*Compared with what* is the third question in [[💎 A chart is an argument and can be cross-examined]]. The most basic comparison of all is with the ordinary rate: [[💎 A number without its base rate is a story]]."
East_Opposite: People are moved by one story far more than by two columns. Snow's comparison did not persuade the authorities of his day; a single case often does what a table cannot.
South_Downstream: A fact I keep about how a diagram of two causes of death changed an army's hospitals, and my reading of why the scorecard review went the way it did.
Action_Items:
  - text: Open the next readout with the two groups and what makes them alike
    completed: true
  - text: Put a comparison row beside the weighted score in the scorecard prototype
    completed: false
  - text: Redo my own confounded comparison the way Hana suggested
    completed: false
syl-icon: 🚰
Dashboard_Prefix: PERMANENT NOTE
created: 2025-06-07
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A fact on its own rarely moves anyone. *Many people died near the pump* is a tragedy. *People supplied by one water company died at many times the rate of their neighbours supplied by the other* is an argument. What changed is not the amount of data. The second sentence holds two groups side by side, alike in everything except the thing in question. **Evidence persuades when it compares.**
>
> John Snow's map of the Broad Street pump is the famous picture, but the stronger work is his comparison of two water companies serving the same London streets. Houses next door to each other, the same air, the same poverty, different pipes: one company drew from the river below the city's sewers, the other from above them. Chance had run an experiment and he read the result. Florence Nightingale made the same move with army deaths. She set those from wounds beside those from preventable disease, and the picture carried its own conclusion.
>
> A comparison answers the question a sceptic is about to ask, which is *as opposed to what?* A lone number invites every alternative explanation. A fair comparison has dealt with most of them before anyone speaks.
>
> At work this has changed how I open. I do not show what a feature did. I show customers with it beside customers without it, or the same dispatcher before and after, and I say first what makes the two groups alike. When the scorecard prototype confused everyone in November, part of the trouble was that a weighted score is a number with nothing beside it.
>
> The weakness is in the word *fair*. Two groups that differ in more than one way make a comparison that persuades just as well and is wrong. My own course project had exactly that fault until Hana caught the confounded variable.
>
> **How this note changed**
>
> - *7 June 2025*: First version, the week of the final exam. Snow and Nightingale only.
> - *16 November 2025*: Added the scorecard review: a weighted score has nothing beside it.
> - *23 November 2025*: Added my own confounded comparison, with thanks to Hana.

```sylvics-view
EntityDashboardHero | {section: 1}
```
