---
AreaType:
  - Business & Career
Cluster:
  - Business
  - Strategy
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
  - "[[📖 Cagan on product discovery]]"
  - "[[📖 Torres on opportunity trees]]"
West_Similar_Files:
  - "[[💎 A finished small thing teaches more than an unfinished large one]]"
  - "[[💎 An opportunity is a customer problem and not a feature in disguise]]"
Center_Mechanism: The cost of being wrong **rises with every stage** an idea passes through. An interview tests an assumption for hours, a prototype for days, a release for months and for a slice of customer trust. Moving the test earlier buys the same knowledge for less.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📂 Carrier Scorecards discovery]]"
  - "[[♦️ Product discovery]]"
Last Opened: 2025-11-30
Implications: |-
  - No idea of mine enters a sprint until **someone has watched a customer do the job** it is meant to help.
  - I put a number on discovery in planning: hours and train fares, set against a sprint.
  - I stop when the answers repeat. Feeling ready is not the signal.

  **Still open.**

  - How many interviews before the answers repeat? Eight is my working number and I cannot defend it.
  - What is the discovery equivalent of a load test: something that can **fail** on a date?
  - Who pays for discovery when the roadmap is already full?
Source:
  - "[[📖 Cagan on product discovery]]"
  - "[[📖 Torres on opportunity trees]]"
North_Upstream: "[[📖 Cagan on product discovery]]: the risks of value, usability, feasibility and viability should be met before the build. [[📖 Torres on opportunity trees]]: discovery as a weekly habit, where I had treated it as a phase."
West_Similar: "[[💎 A finished small thing teaches more than an unfinished large one]]: a shipped small thing is discovery by other means. [[💎 An opportunity is a customer problem and not a feature in disguise]]: discovery is only cheap when it is aimed at a problem. Aimed at my own solution it is expensive."
East_Opposite: Customers describe the past well and the future badly. A product that changes how the work is done cannot be found by asking, and some of the best decisions at Halden were made by people who stopped interviewing and built.
South_Downstream: "Being tried properly, for the first time, in [[📂 Carrier Scorecards discovery]]. It is the main thing I practise under [[♦️ Product discovery]]. The expensive lesson is [[🕰️ The launch nobody used]]."
Action_Items:
  - text: Sit on a dispatch floor before the next planning round
    completed: true
  - text: Book the two design-partner sessions for scorecards
    completed: true
  - text: Write down the kill criteria before the November prototype sessions
    completed: false
syl-icon: 🔦
Dashboard_Prefix: PERMANENT NOTE
created: 2025-03-30
updated: 2025-10-06
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Finding out that an idea is wrong costs an afternoon in discovery and a quarter in delivery. The saving is so large that I should be doing far more discovery than feels comfortable.
>
> The arithmetic is not subtle. Eight customer interviews are about eight hours of talking, the same again of preparation and notes, and one train ticket. A sprint is six people for two weeks. If the interviews kill one bad idea in five, they have paid for themselves several times over. They rarely kill an idea outright, though. More often they bend it, and that is where most of the value is.
>
> **Still I under-invest, every time.** Discovery produces nothing I can demo. Delivery produces tickets that close. A week of interviews looks from outside like a week of chatting, and a week of building the wrong thing looks like progress until the day it ships.
>
> I have paid full price once. In 2021 I spent nine months on a carrier onboarding wizard that eleven people used in its first quarter. Nobody had watched a carrier onboard. Against that, one morning on a dispatch floor in Rotterdam this February showed that the pilot's list was too long to use. I have never bought a cheaper finding.
>
> So the rule is to buy information where it is cheapest, and it is cheapest before the code exists.
>
> It breaks down at the edges. Discovery cannot find what only real load and real data reveal: the launch taught me that in one night, and [[💎 Reality has more detail than any plan can hold]] is the note that contradicts this one. It can also turn into a refuge. A ninth interview is easier than a decision. [[💎 A finished small thing teaches more than an unfinished large one]] is the corrective, since at some point the cheapest experiment left is a small thing actually shipped.

```sylvics-view
EntityDashboardHero | {section: 1}
```
