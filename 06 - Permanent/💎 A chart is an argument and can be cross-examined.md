---
AreaType:
  - Business & Career
Cluster:
  - Communication
  - Science
Topics:
  - Design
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
  - "[[📖 Huff on charts that lie]]"
West_Similar_Files:
  - "[[💎 An interval is more honest than a point]]"
  - "[[💎 Evidence persuades when it compares]]"
Center_Mechanism: Every chart encodes decisions about scale, scope, comparison and emphasis. Those decisions shape the conclusion as much as the data do, and they are invisible unless asked about. Asking returns the chart to the status of a claim with an author.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 38 - The chart that won the meeting]]"
  - "[[🧭 Five questions to ask a chart]]"
  - "[[📝 Idea - Why dashboards lie politely]]"
Last Opened: 2025-11-16
Implications: I ask at least **one of the five out loud** in any review where a chart carries the decision, starting with my own slides the evening before.
Source:
  - "[[📖 Huff on charts that lie]]"
North_Upstream: A short old book on truncated axes, convenient averages and the comparison that was left out.
West_Similar: "The honest answer to the axis question is often a range: [[💎 An interval is more honest than a point]]. The third question is the whole of [[💎 Evidence persuades when it compares]]."
East_Opposite: Most charts are made in a hurry by honest people. Treating every colleague's slide as hostile testimony is tiring, and it teaches a team to stop showing data at all.
South_Downstream: An issue, the five questions as a routine, and a hook for a piece on dashboards that is still only a hook.
Action_Items:
  - text: Run the five questions over my own slides the evening before a review
    completed: true
  - text: Ask one of the five out loud in the next roadmap review
    completed: true
  - text: Turn the dashboards hook into a draft or delete it
    completed: false
syl-icon: 📈
Dashboard_Prefix: PERMANENT NOTE
created: 2025-04-19
updated: 2025-06-29
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A chart looks like a window. It is a piece of advocacy. Somebody chose what to count, where the axis starts, which months to include, what to leave out and what colour the good news is. None of that is dishonest in itself. All of it is choice, and **a choice can be questioned in a way that a fact cannot.** Treating a chart as testimony is what lets me cross-examine it.
>
> Five questions do most of the work, and they fit in the time it takes someone to say *as you can see*:
>
> 1. **What is the axis?** Where it starts, what the unit is, whether the scale is doing the persuading.
> 2. **What is missing?** The months before the window, the segment that was filtered out, the customers who left.
> 3. **Compared with what?** A rising line means nothing without the line it should be read against.
> 4. **Who made it, and what do they need it to say?**
> 5. **What would change it?** If no possible data could make this chart look bad, it is decoration.
>
> I keep the list because of a chart that won a meeting this spring. It was true, and it persuaded for reasons that had little to do with being true: where the axis began and what had been left off. Nobody asked. I noticed on the tram home that I had not asked either.
>
> Dashboards are the difficult case, because nobody presents them and so nobody feels addressed. They make their argument politely, every morning, to people who have stopped reading it as one.
>
> The limit: cross-examination is cheap, and it can become a way of never accepting any evidence. The questions are for understanding the chart, not for winning against it.

```sylvics-view
EntityDashboardHero | {section: 1}
```
