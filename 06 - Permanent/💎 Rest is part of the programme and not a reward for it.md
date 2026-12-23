---
AreaType:
  - Health
  - Spirituality & Meaning
Cluster:
  - Health
  - Personal Development
Topics:
  - Psychology
  - Productivity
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
  - "[[📖 Burkeman on finitude]]"
West_Similar_Files:
  - "[[💎 One missed day does not break a habit]]"
  - "[[💎 Delays make a sensible reaction look like the wrong one]]"
Center_Mechanism: Stress and recovery are **one cycle**, and the gain is laid down in the second half. Treating rest as a reward makes it conditional on being finished, and since the work is never finished, the condition is never met. Scheduling it in advance removes the condition.
East_Opposite_Files:
  - "[[💎 Evenings are the only hours nobody is paying for]]"
South_Downstream_Files:
  - "[[🧭 Rest]]"
  - "[[🧪 A deload week on purpose]]"
  - "[[💭 I rest without earning it]]"
Last Opened: 2025-11-23
Implications: |-
  - The easy week is in the block **before** the block starts.
  - One evening a week has nothing in it, and I do not move it to make room.
  - When I notice myself arguing that I have not earned a rest, I treat that as the symptom.
Source:
  - "[[📖 Burkeman on finitude]]"
North_Upstream: "[[📖 Burkeman on finitude]]: the decks never clear, so anything postponed until they do is postponed for ever. Bram said it first, in fewer words, with a whiteboard."
West_Similar: "[[💎 One missed day does not break a habit]] covers the unplanned gap and this covers the planned one. [[💎 Delays make a sensible reaction look like the wrong one]] explains why rest feels useless at the time: the result turns up after the week is over."
East_Opposite: "[[💎 Evenings are the only hours nobody is paying for]] pulls the other way. If the evenings are the only hours I own, then spending one doing nothing looks like waste, and the newsletter and the course both live there. I have not settled this. Some weeks the evening is the rest, and some weeks it is the second shift."
South_Downstream: "It became a value, [[🧭 Rest]], the one I break most. The evidence is [[🧪 A deload week on purpose]]. The sentence I say with least conviction is [[💭 I rest without earning it]]. The taught principle underneath is [[🧩 Progressive overload]]."
Action_Items:
  - text: Ask Bram to mark the deload weeks in the block plan from the start
    completed: true
  - text: Keep one empty evening a week through block three
    completed: false
  - text: Work out what made August restful and July not
    completed: false
syl-icon: 🛌
Dashboard_Prefix: PERMANENT NOTE
created: 2025-03-30
updated: 2025-07-27
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> I have always filed rest under payment: do the work, then collect. The deload week took that apart.
>
> From 24 to 30 March Bram had me lift light on purpose. Nothing was wrong with me that week, apart from a taped finger. The easy week was written into the block before the block began, in the same pen as the heavy ones. The week after, I lifted more. **The adaptation happens in the recovery, not in the session.** A programme without rest in it is only the half that feels like effort.
>
> Once I saw it in the gym I saw the accounting error everywhere else. If rest is a reward, I only get it after finishing, and the work I do does not finish. So the reward never comes due, and what I call discipline is a debt I keep rolling over. Burkeman says the same from the other side: the decks will not be cleared, so waiting until they are is waiting for good.
>
> The practical form is dull. Rest goes into the plan at the same time as the work, with a date, and is not renegotiated on the day by the person who feels fine.
>
> It supports [[💎 One missed day does not break a habit]], because a planned easy day and a missed day look alike on the tracker and are opposites. It rests on [[💎 Delays make a sensible reaction look like the wrong one]]: the benefit of a deload arrives a week late, which is exactly why it feels like nothing while it is happening.
>
> **Where I might be wrong.** One deload week is one data point, and I lifted more afterwards partly because the block was designed that way. I am leaning hard on a single good Monday.
>
> The larger doubt is the transfer. Muscle demonstrably rebuilds in recovery. Whether a product manager's judgement does is a nice analogy and I cannot test it. The July weeks were restful on paper and did me no good at all, so rest and idleness are clearly not the same thing, and this note does not yet say what separates them.
>
> **How this note changed**
>
> - *30 March 2025*: Written at the end of the deload week, as a claim about training only.
> - *27 July 2025*: Added Burkeman after the flat weeks. It is now a claim about work as well, and I trust it less there.

```sylvics-view
EntityDashboardHero | {section: 1}
```
