---
AreaType:
  - Personal Growth
Cluster:
  - Psychology
  - Education
Topics:
- Science
Status: 🌰 Seed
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
  - "[[📖 Ebbinghaus on forgetting]]"
West_Similar_Files: []
Center_Mechanism: Loss is **front-loaded**. A review placed just after the steep drop costs little and resets the curve at a shallower slope.
East_Opposite_Files: []
South_Downstream_Files: []
Last Opened: 2025-09-16
Implications: ""
Source:
  - "[[📖 Ebbinghaus on forgetting]]"
North_Upstream: "[[📖 Ebbinghaus on forgetting]]: one man, lists of nonsense syllables, and a careful measure of how much less effort the second learning took."
West_Similar: ""
East_Opposite: ""
South_Downstream: ""
Action_Items: []
syl-icon: 📉
Dashboard_Prefix: PERMANENT NOTE
created: 2025-04-26
updated: 2025-06-12
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> **Most of what I am going to forget, I forget in the first day or two. After that the loss slows to a crawl.** So the cheapest moment to look at something again is soon, while a little effort still brings it back.
>
> That is the whole seed. The curve and its formula are in the concept note. I do not need to re-derive them here.
>
> What I can add is the one time I tested it on myself. Until April my lecture notes were written on Tuesday night and next opened in the week of the exam, by which time they read like someone else's. The midterm was a 68. For the six weeks before the final I looked at each lecture again within two days and then at widening gaps, and the final was a 74. Six marks, one student, a calmer spring: I would not publish it. But it matched what the curve says should happen.
>
> The part I have not worked out is why this feels wrong while I am doing it. Reviewing on Thursday what I heard on Tuesday feels wasteful, because I still half know it. That half-knowing is the whole point, and it is also why I skip the review.
>
> It breaks down for anything I use daily, which needs no schedule, and for anything I never understood in the first place. Review keeps hold of what was learned. It does not learn it for me. It is the reason behind [[💎 Notes should be written for the person who has forgotten everything]], and a cousin of [[💎 A habit takes months and not three weeks]]: both are about a curve that is steep early and flat late, and about my habit of judging by the steep part.

```sylvics-view
EntityDashboardHero | {section: 1}
```
