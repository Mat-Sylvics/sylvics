---
Cluster:
  - Systems
  - Sociology
Topics:
  - Society
  - Business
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
  - "[[📖 Meadows on why systems surprise us]]"
West_Similar_Files:
  - "[[💎 Local efficiency can lower the output of the whole]]"
  - "[[💎 Changing a parameter is the weakest way to change a system]]"
Center_Mechanism: People act reasonably on the information, incentives and constraints in front of them. Those are set by the structure. Replace the person and keep the structure, and the same reasonable response produces the same result.
East_Opposite_Files:
  - "[[💎 Important problems are chosen and not assigned]]"
South_Downstream_Files:
  - "[[🧠 Most problems are structure, not people]]"
  - "[[📝 Issue 41 - When the org chart moves]]"
  - "[[☕ Launch retrospective]]"
Last Opened: 2025-11-16
Implications: |-
  - In a review I ban the question *who* for the first half hour.
  - When someone underperforms after a change, I look at what the change did to their queue **before** I look at them.
  - I describe problems to Katarina as arrangements, with the names left out, and add names only if the arrangement cannot explain it.

  **Still open.** How long do I give a structural explanation before I accept that it is the person? I have no rule, only a feeling that it is longer than most managers wait and shorter than I would like.
Source:
  - "[[📖 Meadows on why systems surprise us]]"
North_Upstream: People decide well with what they can see, and the system decides what they can see. Policy resistance and drift to low performance are structural, not moral.
West_Similar: "[[💎 Local efficiency can lower the output of the whole]] is one structure doing this to good people. [[💎 Changing a parameter is the weakest way to change a system]] says where in the structure to push."
East_Opposite: "Structure explains the average and not the exception. Somebody chose to work on the problem that mattered when the structure rewarded something else, and [[💎 Important problems are chosen and not assigned]] is about that person."
South_Downstream: A belief I hold with its counter-argument attached, the shape of the March retro, and a carefully worded issue about a reorganisation.
Action_Items:
  - text: Open the retro with the timeline, not the cause
    completed: true
  - text: Draw who waits for whom in the merged team
    completed: true
  - text: Write down one case this year where it really was a person
    completed: false
syl-icon: 🏗️
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-19
updated: 2025-06-08
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Put different people into the same structure and they tend to produce the same results. That is the claim, and it is an empirical one, not a generous one. When a release goes wrong and I ask who did it, I get a name and learn nothing I can use, because the next person in that seat, with the same queue, the same incentives and the same missing information, will do the same thing.
>
> **A blameless review is therefore not kindness. It is accuracy.** Blame is a poor model of cause. It stops the search at the last hand to touch the thing, which is almost never where the fault was made possible.
>
> The launch gave me the test case. On the night of 11 March the Exceptions Inbox began producing duplicates at 23:40, and auto-triage was rolled back at 02:40. It would have been easy to find the last hand on the code and leave it there. The retro asked something else: *what made this easy to ship?* The answers were about a load test we had agreed to make gentler, about where testing sat in the flow, about a date treated as fixed. Five changes came out of ninety minutes, and none of them was a person.
>
> The reorganisation in April was the same lesson at a larger scale. People who had been excellent became slow for a month, because the reporting lines and the queues had moved under them. They had not changed.
>
> So my first question is now about shape: who waits for whom, who knows what and when, and what is rewarded.
>
> **Where I might be wrong.** Sometimes it **is** a person, and reaching for structure then is its own cowardice: it spares me a hard conversation and calls the avoidance systems thinking.
>
> The claim is also convenient for someone in my seat. A product manager who says *it was the structure* is never the one at fault. I should be most suspicious of it when it lets me off.

```sylvics-view
EntityDashboardHero | {section: 1}
```
