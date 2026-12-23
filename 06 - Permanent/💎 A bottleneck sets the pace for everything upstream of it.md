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
  - "[[📖 Goldratt on bottlenecks]]"
West_Similar_Files:
  - "[[💎 A backlog is a stock and only the outflow shrinks it]]"
  - "[[💎 Local efficiency can lower the output of the whole]]"
Center_Mechanism: Throughput of a chain equals the throughput of its slowest link. Upstream steps that outpace it only add to the queue before it; downstream steps are starved whatever their capacity. Improvement anywhere but the constraint changes local numbers and not the total.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 33 - Where the work actually waits]]"
  - "[[📂 Exceptions Inbox general availability]]"
  - "[[🧭 Five focusing steps]]"
Last Opened: 2025-10-26
Implications: |-
  - Stand-up starts at the queue in front of testing, not with a round of the room.
  - I do not start design work the slow step cannot receive within two weeks.
  - *Busy* is no longer evidence of anything.

  *Tested on: the launch, February to March.*
Source:
  - "[[📖 Goldratt on bottlenecks]]"
North_Upstream: A factory novel in which a plant is found to be a queue, and an hour lost at the constraint is an hour lost for the whole plant.
West_Similar: "The queue in front of the constraint is the stock in [[💎 A backlog is a stock and only the outflow shrinks it]]. The busy upstream steps are the subject of [[💎 Local efficiency can lower the output of the whole]]."
East_Opposite: A single fixed bottleneck is a factory idea. In product work the constraint is often a decision nobody will take, and hunting for a slow *step* can be a way of not noticing a slow *person with authority*.
South_Downstream: An issue written on the train back from Rotterdam, the way the launch project was run after the slip, and the five steps as a routine.
Action_Items:
  - text: Put the testing queue at the top of the board
    completed: true
  - text: Stop approving screens until the queue is under a week
    completed: true
  - text: Find the constraint of the merged team before Q3 planning
    completed: true
syl-icon: 🚧
Dashboard_Prefix: PERMANENT NOTE
created: 2025-02-09
updated: 2025-03-30
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Every flow of work has one step that is slowest, and the whole flow moves at that step's speed. Work done faster anywhere before it does not arrive sooner. It arrives at the same time and waits longer. **Speeding up a step that is not the bottleneck produces inventory, not output.**
>
> I learned this by getting it wrong in public. In the run-up to the Exceptions Inbox launch the slow step was QA, and its queue grew every week. I did not look at the queue. I looked at design, which was quick, pleasant to work with and always had something ready to show, and I kept feeding it. We approved more screens and wrote more stories. All of it joined the pile in front of testing, and each addition made the pile harder to reason about. From where I sat the team had never looked more productive.
>
> The useful question turned out to be embarrassingly physical: *where does the work actually wait?* Not who is busiest, since everyone upstream of a bottleneck is busy, but where things sit untouched. Once that was visible the rest followed in order. Stop adding to the pile. Make sure the slow step never does anything another step could do. Only then think about giving it more capacity.
>
> An hour lost at the bottleneck is lost for the whole team. An hour saved anywhere else is a rounding error. This changed what I count as help: often the most useful thing a fast step can do is **slow down on purpose**, or lend its hands.
>
> **Where I might be wrong.** The bottleneck **moves**. Relieve testing and the constraint turns up in review, or in my own approvals. A note that says *QA is the bottleneck* is true for a month.
>
> I may also be flattering myself. It is possible the real constraint in February was the date, and the queue in front of testing was only where the date became visible.

```sylvics-view
EntityDashboardHero | {section: 1}
```
