---
AreaType:
  - Business & Career
Cluster:
  - Systems
  - Economics
Topics:
  - Business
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
  - "[[📖 Forrester on amplification in supply chains]]"
  - "[[📖 Lee, Padmanabhan and Whang on the bullwhip effect]]"
West_Similar_Files:
  - "[[💎 Delays make a sensible reaction look like the wrong one]]"
  - "[[💎 Pull beats push when the downstream step knows more]]"
Center_Mechanism: Each party forecasts from the orders it receives and adds a buffer against its own uncertainty. The buffered order is the next party's demand signal. Variance therefore grows at every step, and lead times turn the growth into oscillation.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 48 - Notes from a freight conference]]"
  - "[[📂 Carrier Scorecards discovery]]"
Last Opened: 2025-12-07
Implications: |-
  I pass on the **original sentence** from a customer alongside my reading of it, and I ask Sales for the count of people who said a thing, not the adjective. In scorecard discovery I ask what each party can actually see of the others' numbers.

  **Still open.**

  - Does a scorecard **dampen** the whip, by sharing real performance, or add a new distorted signal that carriers start ordering their behaviour around?
  - What is the product-team equivalent of point-of-sale data? Probably the recording, not the notes.
Source:
  - "[[📖 Forrester on amplification in supply chains]]"
  - "[[📖 Lee, Padmanabhan and Whang on the bullwhip effect]]"
North_Upstream: "A simulation showing that delays and ordering rules alone produce swings, and a later paper naming four causes: demand signal processing, rationing, batching and price variation."
West_Similar: "One link of this chain is [[💎 Delays make a sensible reaction look like the wrong one]]. The cure has the same shape as [[💎 Pull beats push when the downstream step knows more]]."
East_Opposite: Safety margins exist because the world really is uncertain. A chain with no buffers at all transmits every shock at full strength, and shared data does nothing about a six-week lead time.
South_Downstream: The claim got its own note after the conference issue, and it is one of the reasons I think shared carrier data is worth a discovery project.
Action_Items:
  - text: Paste the customer's own sentence above my summary in every discovery note
    completed: true
  - text: Ask Sales for the count of accounts behind *everyone is asking*
    completed: true
  - text: In scorecard discovery, map what each party can see of the others' numbers
    completed: false
syl-icon: 🌊
Dashboard_Prefix: PERMANENT NOTE
created: 2025-11-02
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A small change in what the final customer wants becomes a large change by the time it reaches the people furthest from that customer. Nobody in the chain has to be careless for this to happen. **Each handover adds a safety margin**, and margins multiply.
>
> The shop sees sales rise a little and orders a little more than that, to be safe. The wholesaler sees the order, not the sales, and reads it as a trend. The factory sees the wholesaler's order and adds a shift. Each is responding sensibly to the only number available, and each number is the previous one plus caution. Delay makes it worse, because by the time the extra stock arrives the original bump has passed and everyone corrects downward with the same enthusiasm. Batching, rationing and promotions each add a distortion of their own.
>
> Freight sits at the far end of this whip, which is why carriers experience demand as weather. In Hamburg in October I listened to speaker after speaker describe a volatile market, and most of them were describing their own customers' ordering rules.
>
> It happens inside a product team as well. A customer mentions a problem once. Sales reports it as a pattern, I write it up as a theme, and engineering hears a commitment. By the last step a remark has become a quarter of work.
>
> The remedy is not better forecasting at each link. It is **letting the far end see the near end's real number**: the sales and not the orders, the customer's sentence and not my summary of it.

```sylvics-view
EntityDashboardHero | {section: 1}
```
