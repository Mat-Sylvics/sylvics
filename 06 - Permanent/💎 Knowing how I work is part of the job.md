---
AreaType:
  - Business & Career
Cluster:
  - Personal Development
  - Business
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
  - "[[📖 Drucker on managing oneself]]"
West_Similar_Files:
  - "[[💎 Important problems are chosen and not assigned]]"
  - "[[💎 Makers need half days and managers need hours]]"
Center_Mechanism: Performance depends on **fit between the person and the format**, and the fit is invisible from outside. Most friction with a new manager is format mismatch read as attitude. Stating my own settings, and asking for theirs, turns months of guessing into one conversation.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📌 Draft the promotion case]]"
  - "[[☕ The frank one-to-one]]"
Last Opened: 2025-12-11
Implications: |-
  With anyone I will work with for more than a quarter, I **say the four answers in the first month** and ask for theirs. I write theirs down. Sam now gets feedback from me on paper before we talk, because he asked for it.

  *Last tested: 14 November 2025.*
Source:
  - "[[📖 Drucker on managing oneself]]"
North_Upstream: "[[📖 Drucker on managing oneself]]: know your strengths, how you perform, what you value and where you belong, and then take responsibility for telling the people you work with."
West_Similar: "[[💎 Important problems are chosen and not assigned]]: I cannot choose my problem well without knowing what I am good for. [[💎 Makers need half days and managers need hours]]: the maker mornings are this note applied to a calendar."
East_Opposite: There is a version of this that is only self-regard with a framework. Most of the people I admire at work never thought about how they perform. They adapted to whatever the day was. Adaptability may be worth more than self-knowledge.
South_Downstream: "It gave the case its second page, in [[📌 Draft the promotion case]]. It was first said aloud in [[☕ The frank one-to-one]]."
Action_Items:
  - text: Write my four answers on one page
    completed: true
  - text: Give Sam feedback on paper before we talk
    completed: true
  - text: Ask Katarina for her four answers before the 2026 planning round
    completed: false
syl-icon: 🪞
Dashboard_Prefix: PERMANENT NOTE
created: 2025-09-07
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> I used to think the conditions I work best under were a private matter, like a preference for a window seat. Worth knowing, perhaps, and faintly embarrassing to mention. I now think they are operating data, and that keeping them to myself is a way of doing the job badly.
>
> The questions are simple and I had answered none of them in writing.
>
> - **Do I take things in by reading or by listening?** Reading. Tell me something important in a corridor and I will nod and lose it. Send me two paragraphs and I will come back with a view.
> - **When is my judgement good?** Mornings. After 16:00 I can execute but should not decide.
> - **Do I think alone or in company?** Alone first, then with one person. Almost never in a room of eight.
> - **How do I produce?** By writing my way in.
>
> None of this is unusual. What matters is that a manager cannot see it. For five years Dov and I worked it out by accident and never said it aloud. Then on 1 July I had a new manager, the accident was gone, and the first month was stiff in ways I put down to character. Some of it was only format. I had prepared the way that suited the last person.
>
> So I said it, at the end of July, in plain terms: this is how to get my best work, and what is the same for you? I meant it as information she needed, and that was how she took it.
>
> It breaks down when it becomes a list of conditions. *I am a morning person* is useful to know. *I cannot do afternoons* is a demand, and a job is entitled to some of my worse hours. Self-knowledge also goes out of date, and I have checked almost none of the above this year. It sits beside [[💎 Makers need half days and managers need hours]], which is one of these answers worked out in full, and [[💎 Important problems are chosen and not assigned]].

```sylvics-view
EntityDashboardHero | {section: 1}
```
