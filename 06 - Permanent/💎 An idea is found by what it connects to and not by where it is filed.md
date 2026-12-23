---
AreaType:
  - Personal Growth
Cluster:
  - Knowledge
  - Technology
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
  - "[[📖 Bush on the memex]]"
  - "[[📖 Matuschak on evergreen notes]]"
West_Similar_Files:
  - "[[💎 A system I keep rebuilding is a system I am not using]]"
  - "[[💎 A note is finished when it can be read without its source]]"
Center_Mechanism: "Recall is **associative**: one thought brings up the next. A folder gives a note a single address and makes it invisible from everywhere else. A link with a stated reason gives it as many entrances as it has neighbours, and the reasons add up to an argument."
East_Opposite_Files: []
South_Downstream_Files:
  - "[[04. 🗃️ Notes & Writing]]"
  - "[[Rules for this vault]]"
Last Opened: 2025-09-30
Implications: A new permanent note gets **at least two links with a reason attached** before I close it. I do not ask where it goes. If I cannot find two neighbours, either the idea is new to me, which is rare, or the note is not yet a claim.
Source:
  - "[[📖 Bush on the memex]]"
  - "[[📖 Matuschak on evergreen notes]]"
North_Upstream: "[[📖 Bush on the memex]]: a machine that stores trails of association, imagined in 1945, on the grounds that an index is not how a mind retrieves. [[📖 Matuschak on evergreen notes]]: dense, specific links between small notes."
West_Similar: "[[💎 A system I keep rebuilding is a system I am not using]]: three of my four rebuilds were re-filing exercises. [[💎 A note is finished when it can be read without its source]]: a link is only useful between notes that each stand up alone."
East_Opposite: "Folders are honest about one thing links are not: what kind of object this is. An invoice, a recipe and a meeting note should be found by type, at once, and I would not want to reach the tax letter by association."
South_Downstream: "The map for this cluster is [[04. 🗃️ Notes & Writing]]. The rule against moving things is in [[Rules for this vault]]."
Action_Items:
  - text: Give every new permanent note two reasoned links before closing it
    completed: true
  - text: Prune links that say only that two notes are related
    completed: false
syl-icon: 🕸️
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-25
updated: 2025-04-05
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A folder asks me to decide in advance the one place an idea belongs. The question I will have later is different: what is this idea next to?
>
> I spent 2021 and most of 2022 answering the first one. System two was deep folders, and every new note raised the same problem: is a note about queues *Operations*, *Product* or *Things I read*? Any answer hid it from the other two. When I could not find things I blamed the tree, redrew it, and on an August night deleted six hundred notes because the structure was wrong. It was wrong, but another tree would have been wrong in the same way.
>
> **I do not think by address.** I get to a thought from another thought. Backlogs lead to stocks, stocks to the sabbatical fund, the fund to what counts as enough, and no hierarchy would have filed those three together. A link records the route I actually took. A folder records where I guessed, months earlier, that I would look.
>
> This makes a link worth more than a tag or a location, provided it says *why*. *Related* is nearly useless. *Contradicts*, *is an example of*, *is what I did about it*: those are the trail.
>
> The practical result is that I have mostly stopped caring where a note sits. This vault has folders, I did not design them, and I have not moved one. What I spend the time on is the two or three sentences that tie a new note to its neighbours.
>
> A map still earns its place. It is a list of links with a point of view, and it does the job of a folder without the exclusivity.
>
> **Where I might be wrong.** Links rot too. A note with twenty of them is as hard to use as a folder with two hundred files, and I already have a few that link to everything nearby out of politeness.
>
> I may also be crediting links with what search does. Half the time I find a note by typing three words of its title. That is why the titles are sentences, and it says little for trails.

```sylvics-view
EntityDashboardHero | {section: 1}
```
