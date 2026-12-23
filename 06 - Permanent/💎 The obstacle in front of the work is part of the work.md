---
AreaType:
  - Spirituality & Meaning
Cluster:
  - Philosophy
  - Health
Topics:
- Psychology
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
  - "[[📖 Marcus Aurelius on what is in my control]]"
West_Similar_Files:
  - "[[💎 I can listen to a system but I cannot control it]]"
  - "[[💎 Reality has more detail than any plan can hold]]"
Center_Mechanism: An obstacle **closes the habitual route**, which is usually the one built on existing strengths. The work has to go another way, through the weaker skill that strength had been covering for. The blocked path forces the practice I would not have chosen.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[⚓ The obstacle is part of the work]]"
  - "[[🦾 Finger pulley return protocol]]"
  - "[[🎭 The Careful Climber]]"
Last Opened: 2025-12-06
Implications: |-
  When something blocks a plan I now ask **what it leaves open** before I ask how long until it clears. At work the question is the same: the reorganisation took away half my team and left a roadmap problem I would not otherwise have been handed.

  **Where I saw it:** [[♦️ Climbing technique]] · [[🏋️ Chalkline Climbing]] · [[📂 Exceptions Inbox general availability]]
Source:
  - "[[📖 Marcus Aurelius on what is in my control]]"
North_Upstream: "[[📖 Marcus Aurelius on what is in my control]]: I cannot govern what happens, I can govern what I do with it, and an impediment can be turned into the thing to work on."
West_Similar: "[[💎 I can listen to a system but I cannot control it]]: the finger healed at its own rate and my job was to watch it and respond. [[💎 Reality has more detail than any plan can hold]]: nobody's training plan had *learn footwork by injury* in it."
East_Opposite: This is survivor's reasoning. I can tell the story because it ended well. The same sentence said to someone with a rupture, or to Mum in the first week after her knee, would be an insult. Sometimes an obstacle is only an obstacle and the right response is to wait.
South_Downstream: "Kept as a rule in [[⚓ The obstacle is part of the work]]. The dull, dated detail is in [[🦾 Finger pulley return protocol]]. It changed who I think I am on a wall: [[🎭 The Careful Climber]]."
Action_Items:
  - text: Keep one slab session a month now that crimps are allowed again
    completed: true
  - text: Ask Ilse what the equivalent weak point is for the shoulder
    completed: false
syl-icon: 🪨
Dashboard_Prefix: PERMANENT NOTE
created: 2025-08-17
updated: 2025-12-06
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> When something blocks the work, I treat it as an interruption: a gap until the real thing can resume. Marcus says the opposite, more or less. Whatever stands in the way of an action becomes the material for the next one.
>
> I did not believe this until my finger made the case.
>
> On 15 March I strained a pulley in my left ring finger on a small yellow crimp. The diagnosis was mild and the instruction was tedious: no crimping for six weeks, then slabs and open hands until August. For a climber whose whole method was to hold on harder, that seemed to rule out climbing.
>
> But a slab cannot be pulled up. It has nothing to hold, so the work goes to the feet: where the weight sits, how slowly it shifts, whether I trust a smear of rubber on a hold the size of a coin. For three years I had got past weak footwork by being strong enough in the fingers to ignore it. **The injury removed the workaround.** By the time I was discharged in September I was a better climber than in March, and in December I climbed a grade I had never managed with two good hands.
>
> So the obstacle was the missing part of the syllabus, the part I would never have chosen for myself.
>
> I think it generalises because of what an obstacle does. It blocks the route I had been using, and that route is usually the one that suits my strengths. What is left is the route through whatever I had been avoiding.
>
> It breaks down quickly if I am careless with it. A mild strain is a teacher. A rupture would not have been, and I am suspicious of anyone who finds a lesson in every misfortune, since some of them are only losses. It also only worked because someone qualified told me which loads were safe. It agrees with [[💎 I can listen to a system but I cannot control it]] and [[💎 Reality has more detail than any plan can hold]]: I did not plan any of this.

```sylvics-view
EntityDashboardHero | {section: 1}
```
