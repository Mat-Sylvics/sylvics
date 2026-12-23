---
Cluster:
  - Philosophy
  - Systems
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
  - "[[📖 Meadows on dancing with systems]]"
  - "[[📖 Marcus Aurelius on what is in my control]]"
West_Similar_Files:
  - "[[💎 Delays make a sensible reaction look like the wrong one]]"
  - "[[💎 The obstacle in front of the work is part of the work]]"
Center_Mechanism: A complex system responds to its own structure and history, not to my intent. I can observe its behaviour, change my own inputs and watch what comes back. I cannot set its outputs. Acting as though I could means ignoring the feedback that would have corrected me.
East_Opposite_Files:
  - "[[💎 Changing a parameter is the weakest way to change a system]]"
South_Downstream_Files:
  - "[[🕯️ On wanting to control a launch]]"
  - "[[⚓ Sort what is mine from what is not]]"
  - "[[🎭 The Calm Operator]]"
Last Opened: 2025-12-28
Implications: |-
  - Before I push, I spend a week **watching what the thing already does**.
  - I state plans as bets with a check date, not as promises about outcomes.
  - When I catch myself rehearsing an argument with something that cannot hear me (a tendon, an org chart), I ask what part of this is mine and do only that.
Source:
  - "[[📖 Meadows on dancing with systems]]"
  - "[[📖 Marcus Aurelius on what is in my control]]"
North_Upstream: An essay on getting the beat of a system before disturbing it, and a notebook written by an emperor reminding himself what was and was not his to command.
West_Similar: "Listening takes time because of [[💎 Delays make a sensible reaction look like the wrong one]]. What the system puts in my way is covered by [[💎 The obstacle in front of the work is part of the work]]."
East_Opposite: "Systems do have handles. [[💎 Changing a parameter is the weakest way to change a system]] only makes sense if some ways of changing one are strong, and a person who has found the right handle is not merely listening."
South_Downstream: A reflection written after the slip, an axiom with my caveats attached, and the person I wanted to be in launch week and partly was.
Action_Items:
  - text: List what was mine and what was not in the launch week
    completed: true
  - text: Watch the merged team for a month before proposing any change
    completed: true
  - text: Reread this in a good week and see if I still agree
    completed: false
syl-icon: 👂
Dashboard_Prefix: PERMANENT NOTE
created: 2025-02-02
updated: 2025-09-21
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> There is a kind of competence that consists of making things happen, and for most of my career I thought it was the only kind. This year gave me three lessons in the same sentence: **I can listen to a system, and I cannot control it.**
>
> *The launch.* I had a date, a plan and the authority to push. The load test failed at a third of expected volume anyway. The system had been telling us for weeks, through a QA lead who thought the test too gentle, and I had let a compromise stand because the plan needed it to be fine. Recommending the slip on 12 February was not control. It was the first time that month I acted on what the thing was saying.
>
> *The finger.* A pulley heals at the speed a pulley heals. I could load it on schedule, tape it and stay off small holds. I could not make it September in June, and every attempt to hurry was a way of not listening.
>
> *The reorganisation.* On 29 April the structure I worked in was changed by people who did not ask me, and my manager left. Nothing I did could have altered that. What I could do was learn the beat of the new arrangement before trying to steer anything in it.
>
> Listening is not passivity. It means watching how a system behaves before deciding what it should do, trusting the unwelcome signal over the plan, and making moves small enough to be corrected. It also means sorting, each time, what is mine: **my judgment, my effort and my next move. The outcome is a negotiation.**
>
> I find this harder to believe in a good week than in a bad one.
>
> **Where I might be wrong.** It is a comfortable belief for someone who has just lost a few rounds. *I could not have controlled it* and *I did not try hard enough* feel identical from the inside, and this note gives me no test for telling them apart.
>
> It can also slide into a kind of spectator's wisdom. Katarina does not pay me to listen. At some point the listening has to end in a move.

```sylvics-view
EntityDashboardHero | {section: 1}
```
