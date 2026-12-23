---
AreaType:
  - Spirituality & Meaning
Cluster:
  - Economics
  - Psychology
Topics:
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
  - "[[📖 Simon on satisficing]]"
West_Similar_Files:
  - "[[💎 Enough is a number I have to choose]]"
  - "[[💎 A finished small thing teaches more than an unfinished large one]]"
Center_Mechanism: "Search has a cost and returns diminish. A fixed aspiration level, set in advance, converts an open-ended optimisation into a stopping problem: accept the first alternative that meets it. The level adjusts with experience, up when options are plentiful and down when they are scarce."
East_Opposite_Files:
  - "[[💎 Writing is how I find out whether I understand]]"
South_Downstream_Files:
  - "[[📝 Issue 39 - Enough is a roadmap decision]]"
  - "[[🧭 Enough]]"
Last Opened: 2025-12-21
Implications: |-
  I write the **bar before I look**: for a tool, a hire, a hotel, a feature. Then the first thing over it wins and I stop reading reviews.

  **Still open.** How do I tell a bar that is **rightly** low from one I lowered because I was tired? In July I could not, and I am not sure I could now.
Source:
  - "[[📖 Simon on satisficing]]"
North_Upstream: Aspiration levels as a replacement for optimising, from a paper that takes the limits of the chooser seriously.
West_Similar: "The same move with money is [[💎 Enough is a number I have to choose]]. Stopping is what makes [[💎 A finished small thing teaches more than an unfinished large one]] possible."
East_Opposite: "In writing, *good enough* is where the thinking stops. [[💎 Writing is how I find out whether I understand]] depends on going past the first acceptable sentence to the one that is actually true."
South_Downstream: An issue about scope, and the value I added in April.
Action_Items:
  - text: Write the done-bar into each discovery brief before prototyping
    completed: true
  - text: Leave the itch list alone
    completed: true
syl-icon: 🛑
Dashboard_Prefix: PERMANENT NOTE
created: 2025-07-27
updated: 2025-10-05
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> The best option is only available to someone with unlimited time to look for it. I am not that person, and neither is any team I have worked in. Searching costs hours, attention and whatever I did not do while comparing. Past some point the next hour of looking costs more than the improvement it can find. **Stopping at good enough is not laziness. It is the correct answer to a problem that includes the cost of solving it.**
>
> The discipline is in the order of operations. Decide what *enough* is **before** looking, then take the first option that clears it. If I set the bar afterwards, I set it wherever the option I already like happens to sit. Or I never set it, and the search becomes the project.
>
> I have the scars. Four notes systems, each abandoned for a better one that was always nearly ready, the fourth at 70 percent. I was optimising a tool with no stated bar for what the tool had to do. This year I set the bar first: can I find a note, and can I write the next one. The vault cleared it on the first day, and every item on the itch list since has been an invitation to resume the search.
>
> It holds on a roadmap as well. A feature is done when it clears the aspiration we set in discovery, not when nobody can think of an improvement, because somebody always can.
>
> Two limits. A bar set too low is just a low bar, and when options keep clearing it easily it should go up. And some work is not a search among options at all. A draft does not improve by being accepted early; there, pushing past *fine* is how I find out what I think.

```sylvics-view
EntityDashboardHero | {section: 1}
```
