---
AreaType:
  - Personal Growth
Cluster:
  - Psychology
  - Technology
Topics:
- Design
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
  - "[[📖 Miller on the limits of working memory]]"
West_Similar_Files:
  - "[[💎 A backlog is a stock and only the outflow shrinks it]]"
  - "[[💎 Notes should be written for the person who has forgotten everything]]"
Center_Mechanism: Working memory is a **fixed, small hold**. Anything not written down occupies part of it, so the list exists to free the hold. But a person reading a list is using the same small hold, so the list has to be shown a handful at a time or grouped into chunks.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🔍 Exceptions digest by e-mail]]"
  - "[[🔹 Plan tomorrow's first task]]"
Last Opened: 2025-12-14
Implications: |-
  I now ask two separate questions of any list: **does it hold everything**, and **what does a person see first**. They have different answers and usually different owners. A long list was never the failure. Showing it whole was.

  **Still open.**

  - Is five the right number for the digest, or only the number the dispatchers said first?
  - What is the list equivalent of a *chunk*: a group by cause, by carrier, by lane?
  - Does a card with one line on it work because of the limit, or because I wrote it by hand?
Source:
  - "[[📖 Miller on the limits of working memory]]"
North_Upstream: "[[📖 Miller on the limits of working memory]]: the limit is real, small, and stretched only by recoding items into larger chunks. Miller is careful about the exact number and so should I be."
West_Similar: "[[💎 A backlog is a stock and only the outflow shrinks it]]: the 214 are a stock, and showing five does not shrink it. [[💎 Notes should be written for the person who has forgotten everything]]: both notes start from the fact that my memory is not a place to keep things."
East_Opposite: The counter-case is the expert. A dispatcher of twenty years reads a long list as a few patterns, not as 214 rows, and a digest of five may take away the scan that made them good.
South_Downstream: "At work, [[🔍 Exceptions digest by e-mail]]. At home, one line on a card: [[🔹 Plan tomorrow's first task]]."
Action_Items:
  - text: Write the one-page case for the digest for the Q1 2026 list
    completed: true
  - text: Ask Stellan how he reads a long exception list on a bad morning
    completed: false
syl-icon: 🧮
Dashboard_Prefix: PERMANENT NOTE
created: 2025-08-03
updated: 2025-10-26
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A head holds a handful of things at once. I do not mean that as a weakness to be trained away. It is closer to the width of a doorway, and anything built for a person has to fit through it.
>
> Two consequences follow, and they pull in opposite directions.
>
> The first is that the list must hold everything the head cannot. If a commitment lives only in my memory it is competing for one of very few slots, and it will push out the thing I am actually trying to think about. Writing it down is not tidiness. It is the only way to get the slot back.
>
> The second is the one I missed for a year at work: **a list that holds everything is a store, and a store is not a view.** On a dispatch floor in Rotterdam in February, each dispatcher had 214 open exceptions before nine. We had built that list and were proud of its completeness. Nobody could use it, because nobody can look at 214 of anything. They told us what they wanted instead: five things, at 07:00.
>
> So the design rule has two halves. Keep the full list, because memory cannot. Then show a person only as many items as fit through the door, and choose them well.
>
> My own version is a card with one line on it, written at shutdown. The task list has dozens of entries. The card has tomorrow's first.
>
> It breaks down when the few are badly chosen. A short list hides whatever the ranking got wrong, and the ranking is the hard part. It leans on [[💎 A backlog is a stock and only the outflow shrinks it]]: trimming the view does not drain the stock behind it.

```sylvics-view
EntityDashboardHero | {section: 1}
```
