---
AreaType:
  - Personal Growth
Cluster:
  - Business
  - Knowledge
Topics:
- Productivity
Status: 🌳 Mature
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
West_Similar_Files:
  - "[[💎 Discovery is cheaper than delivery so do more of it]]"
  - "[[💎 Good enough is a rational stopping rule]]"
Center_Mechanism: Learning needs feedback from outside the maker's head, and only something released can receive it. A small complete thing closes that loop quickly and cheaply; a large incomplete one keeps it open, so beliefs go untested however much work is done.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🧠 A finished small thing beats an unfinished big one]]"
  - "[[📝 Issue 35 - What a launch teaches that a plan cannot]]"
  - "[[📜 Pilot with one customer before three]]"
Last Opened: 2025-12-18
Implications: When a piece of work stalls I ask **what the smallest version is that someone else could use this week**, and I ship that. The 400-word issue is now a format I allow myself, not an apology.
Source:
  - "[[📖 Cagan on product discovery]]"
North_Upstream: "Test the risky assumptions before building: whether anyone wants it, can use it, and whether it can be built and sustained."
West_Similar: "The cheap way to finish something small is a discovery test: [[💎 Discovery is cheaper than delivery so do more of it]]. Knowing when small is finished is [[💎 Good enough is a rational stopping rule]]."
East_Opposite: Small finished things can add up to nothing. A sabbatical book is not thirty issues laid end to end, and a career of pilots is a way of never betting on anything.
South_Downstream: The belief this note argues for, the short issue itself, and the pilot decision reviewed in February.
Action_Items:
  - text: Send the 400-word issue
    completed: true
  - text: Add a smallest-usable-version line to every project note
    completed: true
  - text: Sketch the first finished chapter of the book, not the outline
    completed: false
syl-icon: 📮
Dashboard_Prefix: PERMANENT NOTE
created: 2025-03-13
updated: 2025-06-01
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> An unfinished thing can only be judged by its maker, and its maker is the person least able to see it. A finished thing, however small, meets the world, and the world answers with information I could not have produced myself. **What teaches is the contact, and only finished things make contact.** Size hardly enters into it.
>
> So ten percent of a large project and a hundred percent of a small one are not comparable amounts of progress. The first has taught me what I already believed. The second has been used by someone, and I now know one thing that is true.
>
> Two cases from the last six months. In October 2024 we chose to pilot the Exceptions Inbox with one customer where three had been proposed. One pilot, finished, showed us a dispatcher's list too long to read, which no plan had predicted and three half-run pilots would have blurred. And on 13 March, two days after the launch and a rollback at 02:40, I had nothing left for a proper issue. I sent 400 words. It said one thing, and it was read, which the long version I did not write would not have been.
>
> The counter-example is mine too. In 2021 I shipped a carrier onboarding wizard, complete and polished, that eleven people used. It was finished and large, and it taught me late what a small version would have taught me early.
>
> Hence the working rule: **cut scope until the thing can be finished, then finish it.** A small finished thing can grow. A large unfinished one can mostly be defended.
>
> It fails where a thing only works at full size. Half a bridge teaches nothing about traffic. And the single pilot, right as it was, hid a scaling problem that only volume could show.

```sylvics-view
EntityDashboardHero | {section: 1}
```
