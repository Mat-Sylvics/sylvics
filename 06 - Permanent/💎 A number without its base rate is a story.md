---
AreaType:
  - Business & Career
Cluster:
  - Science
  - Psychology
Topics:
- Logic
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
  - "[[📖 Tversky and Kahneman on heuristics]]"
  - "[[📖 Kahneman on two systems]]"
West_Similar_Files:
  - "[[💎 My launch estimates ignore every launch I have seen]]"
  - "[[💎 A significant result is not the same as a true one]]"
Center_Mechanism: Judgment by resemblance substitutes *how typical does this look* for *how frequent is this*. The prior frequency carries most of the information and none of the vividness, so it is dropped. Restoring it turns an impression back into an estimate.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 37 - Base rates for product people]]"
  - "[[🧠 Numbers are an argument, not an answer]]"
  - "[[☕ Pilot review with Kestrel Cargo]]"
Last Opened: 2025-12-07
Implications: No figure goes into a deck of mine without its **denominator and its ordinary-day value**. When someone quotes an average at me I ask for one real day, and I have stopped apologising for it.
Source:
  - "[[📖 Tversky and Kahneman on heuristics]]"
  - "[[📖 Kahneman on two systems]]"
North_Upstream: Representativeness and availability as shortcuts that ignore prior frequency; the fast answer arriving before the slow question.
West_Similar: "The same omission in planning is [[💎 My launch estimates ignore every launch I have seen]]. The same omission in testing is [[💎 A significant result is not the same as a true one]]."
East_Opposite: A base rate describes a crowd, and I am usually deciding about one case I know a great deal about. Ignoring what I know about *this* launch in favour of the average launch is its own error.
South_Downstream: A sponsored issue that still said what I meant, a belief I apply daily, and the meeting where the list-length numbers landed.
Action_Items:
  - text: Add an ordinary-day column to the pilot dashboard
    completed: true
  - text: Put the three questions on a card by the desk
    completed: true
  - text: Ask Bao for the pre-launch rate of auto-cleared exceptions
    completed: true
syl-icon: 📊
Dashboard_Prefix: PERMANENT NOTE
created: 2025-02-16
updated: 2025-04-13
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Give me a number and I will supply a story for it within a second. Suppose someone says that forty exceptions were cleared automatically yesterday. Good, the feature works. But I have not been told how many were cleared on an ordinary day before the feature existed, and without that the forty means nothing at all. **A number becomes evidence only when it is set against how often the thing happens anyway.**
>
> The mind does not ask for this. It judges by resemblance: the vivid case looks like success, so it is success. The base rate is dull, belongs to no one and has no anecdote attached, so it is left out even when it is sitting in the next column.
>
> The pilot review with Kestrel Cargo on 29 January is where this became a working habit. We had flattering totals to show. What landed was the length of a dispatcher's list on an ordinary morning, because that was the base rate of his day, and every other figure could be read against it. Their operations lead has a shorter way of putting it: *show me Tuesday.* An average hides the day somebody actually lived.
>
> Three questions now go on every figure before I repeat it:
>
> - **Out of how many?** A count needs a denominator.
> - **Compared with when?** Last month, last year, before we touched it.
> - **How often does this happen with no cause at all?**
>
> It breaks down when the reference class is wrong. *How often do launches like this slip* depends entirely on what counts as *like this*, and people pick the class that flatters them. A base rate does not settle the matter. It starts an argument about which comparison is fair.

```sylvics-view
EntityDashboardHero | {section: 1}
```
