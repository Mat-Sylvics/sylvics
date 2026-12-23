---
AreaType:
  - Business & Career
Cluster:
  - Communication
  - Knowledge
Topics:
  - Literature
  - Logic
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
  - "[[📖 Zinsser on clutter]]"
  - "[[📖 Orwell on stale language]]"
West_Similar_Files:
  - "[[💎 Writing is how I find out whether I understand]]"
  - "[[💎 A chart is an argument and can be cross-examined]]"
Center_Mechanism: Padding and stock phrases sit where a **decision is missing**. They let a sentence end without committing to a claim. Cutting them only helps after the decision has been made. Before it, cutting gives a shorter sentence that is just as vague.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 51 - Cut the first paragraph]]"
  - "[[⚓ Say the plain thing]]"
Last Opened: 2025-12-18
Implications: On every draft I now **read the second paragraph first** and ask whether the piece could start there. In specs, a sentence with *delight*, *seamless* or *robust* in it gets rewritten as what the user can do afterwards that they could not do before.
Source:
  - "[[📖 Zinsser on clutter]]"
  - "[[📖 Orwell on stale language]]"
North_Upstream: "[[📖 Zinsser on clutter]] on stripping a sentence to what carries weight. [[📖 Orwell on stale language]] on phrases that arrive ready-made and do the thinking for me."
West_Similar: "[[💎 Writing is how I find out whether I understand]]: the draft exposes the gap. [[💎 A chart is an argument and can be cross-examined]]: a chart with too much ink has the same disease, and the cure is the same question."
East_Opposite: "Plainness has its own failure. A short declarative can hide as much as a long hedge, and it sounds more certain while doing it. Some hedges are honest: *I think* is three letters of clutter and sometimes the truest part of the sentence."
South_Downstream: "Published as [[📝 Issue 51 - Cut the first paragraph]]. Kept as a rule of conduct in [[⚓ Say the plain thing]]."
Action_Items:
  - text: Read the second paragraph first on the next three drafts
    completed: true
  - text: Rewrite every spec sentence that contains delight, seamless or robust
    completed: false
  - text: Ask Noor which of my hedges she would keep
    completed: false
syl-icon: 🧹
Dashboard_Prefix: PERMANENT NOTE
created: 2025-11-16
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> When a paragraph of mine is cluttered, I have usually not decided what it says. The extra words are not decoration. They are cover.
>
> I used to treat this as a matter of style, to be fixed at the end by cutting adverbs. It can be fixed that way, a little. But clutter has a cause upstream of the sentence. *It is worth noting that*, *in many ways*, *a number of factors*: each one marks a place where I had not chosen. Which factors? How many ways? Worth noting to whom? The padding fills exactly the space a decision should occupy.
>
> The same goes for borrowed phrases. A ready-made expression arrives with its thinking already done by somebody else, about some other situation. It lets me finish the sentence without finishing the thought. The word I dislike most in product specs, *delight*, is the clearest case I know. It appears in the line where nobody has yet said what the user will actually be able to do.
>
> **The first paragraph is where this collects.** A first paragraph is usually me arriving: clearing my throat, explaining why the subject matters, working up to it. The piece tends to begin at the second. Noor's one cut per draft lands there more often than I would like.
>
> So the order of repair is: decide, then cut. If I cut first I get a shorter vague paragraph.
>
> It breaks down in two places. Some clutter is courtesy, and a hard message stripped to its components can read as contempt. And a plain sentence can be plainly wrong. Clean prose does not prove clear thinking, though cluttered prose is good evidence against it. This agrees with [[💎 Writing is how I find out whether I understand]] and borrows its method from [[💎 A chart is an argument and can be cross-examined]]: both ask what, exactly, is being claimed.

```sylvics-view
EntityDashboardHero | {section: 1}
```
