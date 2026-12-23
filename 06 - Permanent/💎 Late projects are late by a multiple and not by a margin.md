---
AreaType:
  - Business & Career
Cluster:
  - Science
  - Business
Topics:
- Logic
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
  - "[[📖 Bernhardsson on why projects run late]]"
West_Similar_Files:
  - "[[💎 My launch estimates ignore every launch I have seen]]"
  - "[[💎 Reality has more detail than any plan can hold]]"
Center_Mechanism: Durations cannot be negative and have no upper limit, so their distribution is skewed to the right. A typical-case estimate is close to the median; the mean is higher, and a sum of medians underestimates the sum. The error is proportional to the estimate.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 52 - What I got wrong this year]]"
  - "[[📌 Draft the build decision memo]]"
Last Opened: 2025-12-10
Implications: |-
  I pad **by ratio**, and I name the ratio. Estimates leave my desk as a range, low to high, and the conversation is about which item owns the high end.

  **Still open.** What is **my** multiplier? I have one launch measured properly and a handful of remembered ones. Until I have logged estimate against actual for a year, one and a half and three are opinions.
Source:
  - "[[📖 Bernhardsson on why projects run late]]"
North_Upstream: An essay arguing that estimates are medians of a skewed distribution, so the average outcome lies far to the right of the number people quote.
West_Similar: "The same mistake seen from the planner's chair is [[💎 My launch estimates ignore every launch I have seen]]. Where the long tail comes from is [[💎 Reality has more detail than any plan can hold]]."
East_Opposite: A multiplier is an invitation. Announce that everything is doubled and the first estimates shrink to compensate, or the work expands to fill the doubled time. A known pad stops being a pad.
South_Downstream: It goes into the year's list of what I got wrong, and it decides how the build estimate in the January memo will be written.
Action_Items:
  - text: Log estimate against actual for every piece of work over a week long
    completed: true
  - text: Write the build estimate in the January memo as a range with its ratio named
    completed: false
  - text: Work out my own multiplier once a year of the log exists
    completed: false
syl-icon: ✖️
Dashboard_Prefix: PERMANENT NOTE
created: 2025-02-22
updated: 2025-12-06
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A task estimated at two days can finish in one. It cannot finish in minus three. It can, however, take twenty. The possible outcomes are bounded on the good side and open on the bad side, and that lopsided shape has a consequence I managed to ignore for ten years: **lateness scales with the size of the thing, so it is a ratio and not an amount.**
>
> When I say *about two weeks* I am usually naming the outcome I think most likely, or the middle one. For a lopsided distribution the average sits well to the right of both, because the rare long overruns weigh so much. Add up twenty tasks estimated at their middles and the total is not the middle of the project. It is an optimistic number in a careful number's clothes.
>
> This is why a fixed buffer fails. *Add a week for safety* treats the overrun as a constant, as though a three-day task and a three-month project would both slip by the same few days. The honest pad is a multiplier, and it should be larger where I know less. A familiar change might deserve one and a half. An integration with a system nobody on the team has touched might deserve three, and I should say so out loud.
>
> I wrote the first version of this in the low days after recommending the slip. The launch had been planned with a margin. It needed a factor.
>
> Two things I do now. I give a range whose upper end is a multiple of the lower. And I ask of any plan **which single item could run to five times its estimate**, because that item is the schedule.

```sylvics-view
EntityDashboardHero | {section: 1}
```
