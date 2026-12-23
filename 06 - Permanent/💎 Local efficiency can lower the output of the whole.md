---
AreaType:
  - Business & Career
Cluster:
  - Systems
  - Business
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
  - "[[📖 Goldratt on local optima]]"
  - "[[📖 Ohno on waste and pull]]"
West_Similar_Files:
  - "[[💎 A bottleneck sets the pace for everything upstream of it]]"
  - "[[💎 The structure of a system explains more than the people in it]]"
Center_Mechanism: When each part maximises its own throughput, parts that are faster than the constraint overproduce. The surplus becomes queue, the queue creates coordination work, and total flow falls while every local measure improves.
East_Opposite_Files:
  - "[[💎 Makers need half days and managers need hours]]"
South_Downstream_Files:
  - "[[📝 Issue 49 - Local heroes, global slowdowns]]"
  - "[[📜 Stop the inbox-zero habit]]"
  - "[[🧭 Efficiency]]"
Last Opened: 2025-12-14
Implications: I no longer praise a team for being flat out, and I try not to be proud of it myself. The question in a one-to-one is **what is waiting on you**, not *how much are you doing*.
Source:
  - "[[📖 Goldratt on local optima]]"
  - "[[📖 Ohno on waste and pull]]"
North_Upstream: Keeping everyone busy is not the goal of a plant. Overproduction is the worst of the wastes because it hides the others.
West_Similar: "[[💎 A bottleneck sets the pace for everything upstream of it]] says which part actually matters. [[💎 The structure of a system explains more than the people in it]] says why nobody in the busy team is to blame."
East_Opposite: "For one person doing deep work, local efficiency is the whole point. A protected half day is a part optimised without apology, and [[💎 Makers need half days and managers need hours]] is right to defend it."
South_Downstream: "An issue drafted with a cold, the end of inbox zero, and the note that explains why [[🧭 Efficiency]] sits in the archive."
Action_Items:
  - text: Drop the Friday inbox-zero habit
    completed: true
  - text: Ask what is waiting on me in the weekly review
    completed: true
  - text: Leave Monday morning unbooked through the autumn
    completed: false
syl-icon: 🐝
Dashboard_Prefix: PERMANENT NOTE
created: 2025-02-23
updated: 2025-10-26
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A team in which everyone is always busy feels healthy and measures well. It is usually hiding a queue. If every person is fully loaded, nothing can be picked up when it arrives, so everything waits, and the waiting is invisible because no individual is idle. **Utilisation is a measure of the parts. Output belongs to the whole.** The two can move in opposite directions.
>
> The mechanism is simple once seen. Each step, judged on its own throughput, produces as much as it can. Whatever the next step cannot absorb becomes a pile. The pile needs sorting, chasing and re-explaining, which is work, which makes everyone busier still. Making more than the next step can use is the most expensive waste there is, because it disguises itself as diligence.
>
> My own version was the Friday inbox. For fifteen weeks I ended the week at zero messages and felt efficient. What I had built was a fast reply service: quick answers generated quick follow-ups, other people's small questions got my best hours, and the thinking only I could do sat in a queue of its own. I had optimised one desk and slowed the product. I dropped the habit on 25 April.
>
> I had retired *Efficiency* as a value the year before for the same reason. It kept telling me to tune a part.
>
> What I look for now is **slack in the right place**: spare capacity just after the slow step, a morning with nothing in it. Idle time away from the bottleneck costs nothing. A full calendar everywhere costs the week.

```sylvics-view
EntityDashboardHero | {section: 1}
```
