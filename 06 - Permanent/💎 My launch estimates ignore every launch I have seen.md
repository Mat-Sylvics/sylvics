---
AreaType:
  - Business & Career
Cluster:
  - Psychology
  - Business
Topics:
  - Psychology
  - Business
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
  - "[[📖 Kahneman on the planning fallacy]]"
  - "[[📖 Bernhardsson on why projects run late]]"
West_Similar_Files:
  - "[[💎 Late projects are late by a multiple and not by a margin]]"
  - "[[💎 A number without its base rate is a story]]"
Center_Mechanism: Planning from the details of the case at hand produces a best-case scenario with small adjustments. The distribution of outcomes for similar past cases is a better predictor, and it is ignored because each case feels unique from inside.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📜 Slip the launch from 18 February to 11 March]]"
  - "[[📝 Issue 34 - The estimate I gave and the one I should have]]"
  - "[[📌 Close the launch project and write what I would change]]"
Last Opened: 2025-12-07
Implications: Every date I give now comes with **the record of similar work** beside it. If I cannot find a record, I say the estimate is a guess, in that word.
Source:
  - "[[📖 Kahneman on the planning fallacy]]"
  - "[[📖 Bernhardsson on why projects run late]]"
North_Upstream: The inside view and the outside view, read twelve days after the launch; and an essay on why the typical estimate sits well below the average outcome.
West_Similar: "The shape of the error is in [[💎 Late projects are late by a multiple and not by a margin]]. The general rule is [[💎 A number without its base rate is a story]]."
East_Opposite: A date is also a tool. An ambitious one focuses a team, and a date padded to the historical average will be filled to the last day. The honest estimate and the useful deadline may be two different numbers.
South_Downstream: The slip itself, the issue that told it straight, and the closing note of the launch project.
Action_Items:
  - text: Collect first-announced and actual dates for past Halden launches
    completed: true
  - text: Put the six-week average in the launch closing note
    completed: true
  - text: Give the Carrier Scorecards build estimate with its reference class
    completed: false
syl-icon: 🔭
Dashboard_Prefix: PERMANENT NOTE
created: 2025-03-23
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> When I estimated the Exceptions Inbox launch I did what everyone does. I looked at this project: this team, these stories, this customer, the risks I could name. I added the pieces, added a margin for the risks, and arrived at 18 February. It felt rigorous. It was a view from inside, and **the inside view contains no information about how projects like this usually go.**
>
> That information existed, down the corridor. After the launch I went back through eight earlier Halden launches. On average they had arrived six weeks after their first announced date. I had been present for several of them and had sat in their retrospectives. None of it had entered my estimate, because each of those launches came with a story about why it was special, and so did mine.
>
> We slipped on 12 February and launched on 11 March, three weeks late. By the house average I did well. By my own estimate I failed. The second sentence is the misleading one: the estimate was the error, not the project.
>
> What I do now is mechanical on purpose, since judgment is the faculty that fails here:
>
> 1. Write the inside estimate as before.
> 2. Find the reference class and its record: *launches of this size, at this company.*
> 3. Start from the record, and move towards the inside estimate only for reasons I could defend to a stranger.
>
> The uncomfortable part is social. An outside-view date sounds like pessimism, or like not believing in the team. I now think the reverse. Quoting a date that eight predecessors missed is the disrespectful act, because it sets the team up to be late against a number that was never real.
>
> **Where I might be wrong.** Eight launches is a small sample, and I chose which eight after I already knew what I wanted them to say. Some were late for reasons that have since been fixed.
>
> It also suits me. *Everyone is six weeks late* turns my three weeks into a success, and I notice how quickly I reached for it.
>
> **How this note changed**
>
> - *23 March 2025*: Written the morning after reading the chapter. Angry at myself, which shows.
> - *28 March 2025*: Took the anger out. Added the three steps while closing the launch project.
> - *7 December 2025*: Reread for issue 52. The social paragraph is the part I still find hard to act on.

```sylvics-view
EntityDashboardHero | {section: 1}
```
