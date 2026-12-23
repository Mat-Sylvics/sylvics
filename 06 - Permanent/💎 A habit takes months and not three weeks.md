---
AreaType:
  - Personal Growth
Cluster:
  - Psychology
  - Science
Topics:
  - Psychology
  - Science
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
  - "[[📖 Lally on how long a habit takes]]"
West_Similar_Files:
  - "[[💎 One missed day does not break a habit]]"
  - "[[💎 Delays make a sensible reaction look like the wrong one]]"
Center_Mechanism: Automaticity rises quickly at first and then levels off, and the time to reach the plateau varies widely with the person and the difficulty of the act. A short folk deadline falls on the steep part of the curve, where effort is still high, and is misread as failure.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[💡 The median time to form a habit in one study was 66 days]]"
  - "[[🔹 Phone out of the bedroom]]"
Last Opened: 2025-09-28
Implications: |-
  I review a new habit at **ten weeks, not at three**, and I write on its note what week five is expected to feel like, so that week five does not surprise me.

  I budget **66 days** for a new habit, and treat the figure as a middle with a wide range around it.
Source:
  - "[[📖 Lally on how long a habit takes]]"
North_Upstream: "A study that followed volunteers adopting one small daily behaviour: a median of 66 days to automaticity, and a range of 18 to 254."
West_Similar: "Over that many days there will be misses, which is fine: [[💎 One missed day does not break a habit]]. The waiting is one more case of [[💎 Delays make a sensible reaction look like the wrong one]]."
East_Opposite: A deadline that is wrong can still be useful. Three weeks is short enough to start; *most of a year, possibly* might have kept me from trying at all.
South_Downstream: The fact I keep with its range attached, and the habit that began as a thirty-day trial and stayed.
Action_Items:
  - text: Move the review of a new habit from week three to week ten
    completed: true
  - text: Write on each new habit note what week five is expected to feel like
    completed: true
  - text: Check at ten weeks whether statistics practice has become automatic
    completed: false
syl-icon: 🐢
Dashboard_Prefix: PERMANENT NOTE
created: 2025-03-02
updated: 2025-05-04
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> The folk number is twenty-one days. It appeals because it is short, and it is wrong in a way that does damage. On day twenty-two the new behaviour still takes effort, and the natural conclusion is that I have failed, or that I am not the sort of person for whom this works. **I was not failing. I was a third of the way there.**
>
> When habit formation was actually measured, the middle of the group needed about 66 days for a behaviour to become automatic. The more important figure is the spread, which ran from 18 days to 254. Some habits in some people settle in under three weeks. Others take most of a year. Simple acts settle faster than demanding ones.
>
> So I plan in two parts. **Budget 66 days, and expect to be wrong by a wide margin in either direction.** Then decide in advance what day forty will look like: still effortful, not yet automatic, entirely on schedule. Most of the value is in that second part. Effort that was predicted is tolerable. The same effort arriving unannounced reads as evidence against the whole project.
>
> My test case is the phone. It has charged in the hall since 3 February. I set it up as a thirty-day experiment, and at thirty days it worked and was still a nightly argument with myself. It stopped being an argument some time in April, which I only know because I cannot say when. That is about the median, for an act that asks nothing but a walk to the hall.
>
> It has the shape of any slow system: the result arrives long after the input, and the gap is where people give up. The caveat is that one study of fewer than a hundred volunteers is a thin base for a number I now quote as though it were physics.

```sylvics-view
EntityDashboardHero | {section: 1}
```
