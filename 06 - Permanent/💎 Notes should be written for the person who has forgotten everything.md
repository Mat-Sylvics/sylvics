---
AreaType:
  - Personal Growth
Cluster:
  - Knowledge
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
  - "[[📖 Ebbinghaus on forgetting]]"
  - "[[📖 Matuschak on evergreen notes]]"
West_Similar_Files:
  - "[[💎 A note is finished when it can be read without its source]]"
  - "[[💎 Forgetting is fastest right after learning]]"
Center_Mechanism: Context decays faster than the note does. A note written for the warm, present me depends on memory that will be **gone before the note is next opened**. Writing for someone who knows nothing puts the context on the page, which is the one place it survives.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🧪 Spaced review of lecture notes]]"
  - "[[Rules for this vault]]"
Last Opened: 2025-09-28
Implications: Full sentences, no private abbreviations, a date on anything that will age. I no longer write *see above* or *as discussed*. Nobody will remember the discussion, **including me**.
Source:
  - "[[📖 Ebbinghaus on forgetting]]"
  - "[[📖 Matuschak on evergreen notes]]"
North_Upstream: "[[📖 Ebbinghaus on forgetting]] for the shape of the loss: steep at first, then slow. [[📖 Matuschak on evergreen notes]] for the instruction to write notes for a reader, even when the only reader is yourself."
West_Similar: "[[💎 A note is finished when it can be read without its source]] is the same test stated about the note. This one is stated about the reader. [[💎 Forgetting is fastest right after learning]] is the two-sentence reason."
East_Opposite: A journal is the honest exception. The daily note is written for tonight and half its value is that it does not explain itself. Explaining would turn it into a performance.
South_Downstream: "For lectures, [[🧪 Spaced review of lecture notes]]. For everything else, the line in [[Rules for this vault]] that says a literature note is written within a week of finishing or not at all."
Action_Items:
  - text: Strip private abbreviations from the lecture notes of the spring module
    completed: true
  - text: Put a date on every note that will age
    completed: true
  - text: Read one April note cold in December and mark what I could not follow
    completed: false
syl-icon: 🕵️
Dashboard_Prefix: PERMANENT NOTE
created: 2025-04-26
updated: 2025-06-15
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> The person who will read this note is a stranger who happens to have my handwriting. She has not read the book, was not in the meeting and does not remember why any of it seemed important.
>
> I keep writing for a different reader: me, tomorrow, with everything still warm. That reader never turns up. Forgetting is steepest in the first days, so by the time I need a note the context I was relying on has already gone. In 2023 I read thirty-one books and can account for four. Nothing was wrong with my memory. I had left the notes addressed to someone with total recall.
>
> So the working rule is to **assume I have forgotten everything**, and write down what that person would need:
>
> - what the thing is, in a full sentence
> - why I cared on the day
> - what I concluded
> - where to go next
>
> That sounds like more work and is, by about two minutes a note. Against that, an unusable note costs the whole time I spent reading.
>
> It also changes what I leave out. The stranger does not need my excitement, the three adjectives, or the reminder to *think about this more*. She needs nouns.
>
> Where it breaks down: written strictly for a stranger, a note can turn into a small encyclopaedia entry with nothing of me left in it. The stranger still has my taste. I can leave out why Rotterdam mattered to the product, but not what it was like to stand on that floor at ten to nine. And some notes are meant to expire. A shopping list addressed to posterity is a waste of a Saturday.
>
> *The short version: future me is a stranger with my handwriting.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
