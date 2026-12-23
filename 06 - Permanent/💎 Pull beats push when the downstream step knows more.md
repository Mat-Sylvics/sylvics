---
AreaType:
  - Business & Career
Cluster:
  - Systems
  - Business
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
  - "[[📖 Ohno on waste and pull]]"
West_Similar_Files:
  - "[[💎 An exception is information about the process and not a nuisance in it]]"
  - "[[💎 Demand swings grow as they travel away from the customer]]"
Center_Mechanism: Information about real need sits **at the point of use**. Push ignores it, so it produces confidently and in volume from the place that knows least. Pull lets that knowledge set the rate and the mix. The upstream step gives up control and gets relevance in return.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 45 - Pull, do not push]]"
  - "[[🔍 Exceptions digest by e-mail]]"
Last Opened: 2025-12-04
Implications: For every notification, report or digest I now ask **who asked for this, and in what words**. If nobody did, it has to justify itself as an alarm. Calling it information is not enough. I have started applying the same question to my own status updates, and they have got shorter.
Source:
  - "[[📖 Ohno on waste and pull]]"
North_Upstream: "[[📖 Ohno on waste and pull]]: making what nobody has asked for yet is the worst of the wastes, because it hides all the others."
West_Similar: "[[💎 An exception is information about the process and not a nuisance in it]]: an exception is information, and information has a recipient who decides whether it is worth anything. [[💎 Demand swings grow as they travel away from the customer]]: every stage that pushes on a guess adds its own margin, and the guesses compound."
East_Opposite: Nobody pulled the Exceptions Inbox itself into existence. Customers did not ask for it, and we pushed it at them. For anything really new, the upstream step knows something the downstream one does not, and waiting to be asked means waiting for good.
South_Downstream: "Said to readers in [[📝 Issue 45 - Pull, do not push]]. Proposed at work as [[🔍 Exceptions digest by e-mail]]."
Action_Items:
  - text: Find the Rotterdam notes and quote the dispatchers' own request in the digest proposal
    completed: true
  - text: List which exception types must stay pushed
    completed: false
syl-icon: 🧲
Dashboard_Prefix: PERMANENT NOTE
created: 2025-10-19
updated: 2025-10-26
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> When the next step in a process knows better than I do what it needs, I should wait to be asked.
>
> Push means producing on my own schedule and sending the result downstream, ready or not. Pull means the downstream step signals what it needs and I produce that. Ohno's argument for pull is about stock: push fills the factory with parts nobody has asked for yet, and that pile hides every other problem. Mine is narrower, and about knowledge.
>
> **Whoever is closest to the need knows the most about it.** A dispatcher at ten to nine knows which three customers will ring if a lorry is late. I do not, and neither does the system. So when the Exceptions Inbox pushed every exception it could detect, 214 per dispatcher before nine, it was overruling the best-informed person in the chain with the output of the worst-informed. Completeness felt like service to us, and for them it was work.
>
> They had told us what they wanted: five things, at 07:00. That is a pull signal, and it had been sitting in my Rotterdam notes since February. I wrote the issue about it in August. I did not write this note until October, in bed with a cold and a book about a car factory, which says something about how long I can know a thing before I believe it.
>
> The rule has a condition, and the condition is in the title. Pull wins when downstream knows more. It loses when downstream cannot know what to ask for: a new kind of failure, a recall, anything the dispatcher has never seen. Those have to be pushed, and loudly. Without pull the dispatcher drowns in the routine. Without any push she misses the one thing that was new.

```sylvics-view
EntityDashboardHero | {section: 1}
```
