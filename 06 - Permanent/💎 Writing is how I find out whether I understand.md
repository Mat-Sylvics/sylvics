---
AreaType:
  - Personal Growth
Cluster:
  - Knowledge
  - Communication
Topics:
  - Philosophy
  - Literature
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
  - "[[📖 Bacon on studies]]"
  - "[[📖 Zinsser on clutter]]"
West_Similar_Files:
  - "[[💎 Clutter is a failure of thinking before it is a failure of style]]"
  - "[[💎 A note is finished when it can be read without its source]]"
Center_Mechanism: A thought in the head can stay vague indefinitely because nothing forces its parts to connect. A written sentence **must commit** to a subject, a verb and a *because*. Where I cannot supply one, I have found the hole. The difficulty of the writing tells me where the understanding ends.
East_Opposite_Files:
  - "[[💎 Good enough is a rational stopping rule]]"
South_Downstream_Files:
  - "[[🧠 I do not know what I think until I have written it]]"
  - "[[🔹 Write 300 words]]"
Last Opened: 2025-12-21
Implications: |-
  - Before a decision meeting I write the recommendation as **one paragraph**. If I cannot, I say so in the meeting.
  - A stuck draft sends me back to the thinking. It no longer sends me to the tool.
  - I ask Sam for the written version first. It is quicker for both of us.

  **Where I saw it:** [[📝 Issue 35 - What a launch teaches that a plan cannot]] · [[📜 Use this system for ninety days without changing it]] · [[♦️ Writing clearly]]
Source:
  - "[[📖 Bacon on studies]]"
  - "[[📖 Zinsser on clutter]]"
North_Upstream: "[[📖 Bacon on studies]]: the three verbs, and exactness as the one that belongs to writing. [[📖 Zinsser on clutter]]: an unclear sentence usually comes from an unclear thought."
West_Similar: "[[💎 Clutter is a failure of thinking before it is a failure of style]] diagnoses the same failure from the reader's side. [[💎 A note is finished when it can be read without its source]] is this test applied to a single note."
East_Opposite: "[[💎 Good enough is a rational stopping rule]]. Writing until I am exact has no natural stopping point, and an exact memo delivered after the decision is worth less than a rough one before it. On 12 February the recommendation had to come at 15:00 and the understanding arrived at midnight. The order was wrong and I would do it again."
South_Downstream: "Held as a belief in [[🧠 I do not know what I think until I have written it]]. Practised, about three days in five, as [[🔹 Write 300 words]]."
Action_Items:
  - text: Write the one-paragraph recommendation before every go or no-go
    completed: true
  - text: Keep the kitchen-table 300 words on mornings after a bad night
    completed: false
  - text: Ask Noor whether her question each fortnight lands where the draft was hardest
    completed: false
syl-icon: 🖋️
Dashboard_Prefix: PERMANENT NOTE
created: 2025-03-01
updated: 2025-08-10
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> I can hold an opinion for months without knowing whether I understand it. Speaking does not expose the gap. In conversation I can gesture, the other person nods, and we both supply the missing step. A page will not nod.
>
> Bacon divided it into three: reading fills a person, talk makes them quick, and writing makes them exact. *Exact* is the word I keep. Writing does not make me cleverer or better informed. It shows me precisely where the argument stops and the confidence carries on without it.
>
> The mechanism is that a sentence has to commit. To write *the launch should slip because the test failed* I have to decide what *because* is doing there. Failed at what volume? Compared with what? What would have had to be true for me to say go? Each of those is a question my head had been stepping around.
>
> The night of 12 February is my best case. I had recommended the slip at 15:00 on something close to instinct. I was right, as it turned out, but I did not know why until I wrote the memo. Three paragraphs in I found that half my reasons were one reason said twice, and that the strongest argument was one I had not made in the room at all.
>
> So I treat **a draft as a test**. If the paragraph will not come, the thinking is unfinished, and no amount of rearranging my notes will finish it.
>
> This supports [[💎 Clutter is a failure of thinking before it is a failure of style]], which is the same claim read off the finished page, and it is the reason [[💎 A note is finished when it can be read without its source]] works as a standard. It breaks down for anything I know with my hands. I can cook the leeks properly and could not write a correct paragraph about why.

```sylvics-view
EntityDashboardHero | {section: 1}
```
