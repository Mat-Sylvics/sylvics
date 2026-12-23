---
AreaType:
  - Relationships & Social
Cluster:
  - Philosophy
  - Relationships
Topics:
- Literature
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
  - "[[📖 Ishiguro on dignity and wasted devotion]]"
  - "[[📖 Emerson on self-trust]]"
West_Similar_Files:
  - "[[💎 Important problems are chosen and not assigned]]"
  - "[[💎 Knowing how I work is part of the job]]"
Center_Mechanism: Not asking **feels like self-possession** because it avoids the exposure of a refusal. But it hands the decision to people who may not know there is one to make, and it turns a wish into a grievance. Composure shows in how I ask and how I take the answer, and saying nothing does not demonstrate it.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🧠 Asking is not the same as demanding]]"
  - "[[🕯️ Stevens and the promotion file]]"
  - "[[📂 Promotion case for Group Product Manager]]"
Last Opened: 2025-12-11
Implications: |-
  - When I want something at work I **say it in one sentence, to the person who can grant it**, within the month.
  - I separate the asking from the outcome. A no after a clear question is a result. A no I never gave anyone the chance to say is only waiting.
  - I watch for the phrase *good work speaks for itself*. I have never heard it from someone who got what they wanted.
Source:
  - "[[📖 Ishiguro on dignity and wasted devotion]]"
  - "[[📖 Emerson on self-trust]]"
North_Upstream: "[[📖 Ishiguro on dignity and wasted devotion]]: what Stevens calls dignity, and what it cost him. [[📖 Emerson on self-trust]]: the instruction to speak my own mind in my own words. I take that part and leave the idea that I need nobody."
West_Similar: "[[💎 Important problems are chosen and not assigned]]: an important problem has to be claimed, and claiming is a kind of asking. [[💎 Knowing how I work is part of the job]]: telling a manager how I work is the small, daily version of the same nerve."
East_Opposite: The restraint is not worthless. A colleague who asks for everything, loudly, every cycle, is exhausting, and some of what I admire in Priya is that she never lobbies. There is a way of asking that really does cost dignity. This note covers the mistake I was making and not the opposite one.
South_Downstream: "As a belief, [[🧠 Asking is not the same as demanding]]. The longer, less tidy version is [[🕯️ Stevens and the promotion file]]. The test of it was [[📂 Promotion case for Group Product Manager]]."
Action_Items:
  - text: Ask for the role out loud
    completed: true
  - text: Write down the two named gaps and a date for each
    completed: true
  - text: Ask again in the 2026 cycle, in one sentence
    completed: false
syl-icon: 🎩
Dashboard_Prefix: PERMANENT NOTE
created: 2025-08-30
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> For most of my working life I have confused two things: carrying myself well, and never asking for anything. I believed they were the same virtue. They are not, and the second can pass for the first for decades.
>
> Stevens, the butler in the one novel I read this year, has a theory of dignity. It consists of never letting the private person show through the professional one: no complaint, no request, no opinion that was not asked for. He holds to it perfectly. By the end it has cost him the one person who might have loved him, and it has put his whole working life at the service of a man who did not deserve it. He never asked anything of either of them. He would have called that restraint.
>
> I read it on a jetty in August and recognised the posture straight away. I was promoted to senior in 2023. For the two years after that I did the work of the next role and waited for somebody to notice, because asking seemed grasping. I told myself good work speaks for itself and that I was above lobbying. Leona took that apart over lunch in July with a single question about what I was waiting to be given.
>
> **Self-respect was not what kept me quiet.** I was afraid, and I had dressed the fear up as self-respect. Not asking keeps me safe from being refused, and it lets me keep a private grievance in place of a public answer.
>
> I think dignity is being able to say what I want in an even voice and hear the answer without falling apart. That needs more composure than silence does.
>
> I asked on 31 July. In November the answer was not this cycle. I would rather have that than Stevens's alternative, where the question is never put and so can never be settled.
>
> **Where I might be wrong.** I asked and was refused, so I am inclined to defend the asking. If Greta had waited quietly and I had lobbied, this note would read as an excuse.
>
> I may also be unfair to Stevens, and to my father, who never asked for a thing at the river port and whom I would not call undignified. There is a dignity in service without demand, and I have not worked out where it ends and the fear begins. From inside, the two feel the same.
>
> *Where it arrived: A jetty at Lake Bohinj, late August.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
