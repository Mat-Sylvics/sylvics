---
AreaType:
  - Business & Career
Cluster:
  - Strategy
  - Personal Development
Topics:
  - Business
  - Philosophy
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
  - "[[📖 Hamming on important problems]]"
West_Similar_Files:
  - "[[💎 Knowing how I work is part of the job]]"
  - "[[💎 Dignity is not the same as never asking for anything]]"
Center_Mechanism: Organisations hand out work that is **already understood**. The most valuable problems are not yet clear enough to assign, so they go to whoever names them and argues for them. Waiting for a good assignment selects for the well-specified problem over the important one.
East_Opposite_Files:
  - "[[💎 The structure of a system explains more than the people in it]]"
South_Downstream_Files:
  - "[[📝 Issue 47 - Who chose your important problem]]"
  - "[[📂 Promotion case for Group Product Manager]]"
  - "[[📜 Ask for the promotion out loud]]"
Last Opened: 2025-12-11
Implications: Each quarter I write down **the most important problem within my reach** and what share of my time it got. If the share is zero twice running, that goes on the agenda with Katarina. I do not save it for the yearly review.
Source:
  - "[[📖 Hamming on important problems]]"
North_Upstream: "[[📖 Hamming on important problems]]: keep a short list of the important problems, and be honest about why today's work is not on it."
West_Similar: "[[💎 Knowing how I work is part of the job]]: choosing well depends on knowing what I am good for. [[💎 Dignity is not the same as never asking for anything]]: for three years I mistook waiting to be chosen for good manners."
East_Opposite: "[[💎 The structure of a system explains more than the people in it]], which I also believe. If structure explains more than people, then who works on what is mostly decided by the org chart, and telling an individual to choose better is close to blaming her for the reorganisation. Both are true. I can choose inside a structure, and the structure sets how much choosing there is."
South_Downstream: "Put to readers in [[📝 Issue 47 - Who chose your important problem]]. Put to the committee in [[📂 Promotion case for Group Product Manager]]. It began with [[📜 Ask for the promotion out loud]]."
Action_Items:
  - text: List the three important problems in the Operations Suite, in my own view
    completed: true
  - text: Ask Katarina which of them she would back
    completed: false
  - text: Put the quarterly share-of-time number in the review template
    completed: false
syl-icon: 🧗
Dashboard_Prefix: PERMANENT NOTE
created: 2025-09-27
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Hamming's question to his colleagues was roughly this: what are the important problems in your field, and why are you not working on them? I put it to my own roadmap and did not much like the result.
>
> Writing the promotion case meant listing what I had worked on for two years. Nearly every line began with someone else's verb. *Asked to. Given. Picked up after.* The work was good. But I could not find the line where I had looked at the whole of Halden Flow, decided what mattered most, and argued my way onto it.
>
> That is the claim. **Nobody assigns the important problem.** An organisation assigns what it already understands well enough to write a ticket for. The problems that matter most are usually the ones not yet legible enough to hand out, so the only way to get one is to choose it and make the case.
>
> It is uncomfortable because being assigned is safe. If the assigned thing fails, the assignment was wrong. If the chosen thing fails, I was.
>
> I am not saying every task should be important. Most of a job is maintenance and should be. What I am saying is that a portion of the year, perhaps a tenth, ought to go to a problem I picked and can defend, and that for two years my portion was nothing.
>
> It breaks down on leverage. A senior product manager cannot simply choose the company's problem. I can choose within my reach, and I can ask for more reach, which is what the autumn was about. The answer in November was not this cycle. The question was still the right one. This note leans on [[💎 Dignity is not the same as never asking for anything]], since choosing a problem starts with being willing to ask for it, and on [[💎 Knowing how I work is part of the job]].
>
> *Where it arrived: Tram line 4, the day after the case went in.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
