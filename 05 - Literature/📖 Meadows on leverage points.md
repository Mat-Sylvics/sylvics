---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Science
  - Business
  - Society
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
sylvics-fullscreen: true
sylvics-up: "[[📖 0. Literature Masterpage]]"
Dashboard_Theme: Literature
Header_Schema:
  - color: "#c026d3"
    icon: 🚦
    label: Status
    key: Literature_Status
    type: select
    options:
      - 📥 Inbox
      - 🟡 Processing
      - 🟢 Processed
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Topics
    key: tags
    type: multi_select
    options:
      - Philosophy
      - Psychology
      - Technology
      - Productivity
      - Business
      - Science
      - History
      - Art
      - Literature
      - Society
      - Logic
      - Design
    formula: ""
    folder: ""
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
  - color: "#e5e7eb"
    icon: 💎
    label: Permanent Notes
    key: Became
    type: formula
    options: []
    formula: |
      if (!dv || !p || !p.file) return '--';
      let seen = {};
      let n = 0;
      try {
        let own = Array.isArray(p.Permanent_Links) ? p.Permanent_Links : (p.Permanent_Links ? [p.Permanent_Links] : []);
        for (let l of own) {
          let name = String((l && l.path) ? l.path : l).replace(/\[\[|\]\]/g, "").split("|")[0].split("/").pop().replace(/\.md$/, "");
          if (name && !seen[name]) { seen[name] = true; n++; }
        }
        let cited = dv.pages('"06 - Permanent"').where(x => String(x.Source || "").includes(p.file.name));
        for (let x of cited) {
          let name = x.file.name;
          if (name && !seen[name]) { seen[name] = true; n++; }
        }
      } catch (e) {}
      if (n === 0) return { html: "None yet", color: "#f59e0b" };
      return n === 1 ? "1 note" : n + " notes";
    folder: ""
    hideZero: false
Dashboard_Layout:
- color: '#c026d3'
  icon: 📋
  label: Overview
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 📚
  label: SOURCE
  key: Source
  type: vault_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 💎
  label: PERMANENT NOTES
  key: Permanent_Links
  type: link_list
  folder: 06 - Permanent
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  addLabel: + Link a permanent note
- color: '#c026d3'
  icon: 🧵
  label: SYNTHESIS
  key: Synthesis
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#c026d3'
  icon: ✨
  label: KEY IDEAS
  key: Top_Highlights
  type: sylvics_highlights
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🔗
  label: Links
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🕸️
  label: CONNECTIONS
  key: ''
  type: neural_network
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  notInText: true
- color: '#c026d3'
  icon: ⏹️
  label: END OF TABS
  key: ''
  type: end_tabs
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 📝
  label: READING NOTES
  key: Literature_Notes
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🗣️
  label: IN SHORT
  key: In_Short
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Literature_Status: 🟢 Processed
Synthesis: |-
  *Paraphrase, not quotation: the whole essay, [[📰 Leverage Points - Places to Intervene in a System]].*

  Meadows ranks twelve places to intervene in a system, from weakest to strongest. At the bottom are **numbers**: rates, budgets, targets, dates. They are where almost all the arguing happens and they rarely change behaviour, because the loops that produced the old number will produce it again. In the middle are the **loops** themselves: the strength of the corrections, the length of the delays, and above all **who gets to see what**. Near the top are the **rules**, the power to change the rules, and the **goal** the whole thing serves. At the very top sits the paradigm, the set of assumptions nobody states because nobody thinks they are assumptions.

  She adds a warning she took from Jay Forrester: people often find the right lever and push it the wrong way.

  Everything I negotiated in January was a parameter.
Permanent_Links:
  - "[[💎 Changing a parameter is the weakest way to change a system]]"
Top_Highlights:
  - highlight: "Twelve to ten are the physical things: numbers, buffer sizes, and the layout of stocks and flows. Expensive or slow to change, and low in effect."
    notes: A launch date is a number. So is headcount. I spend most of my week here.
  - highlight: "Nine to seven are about loops: the length of delays, the strength of balancing loops, the gain of reinforcing ones."
    notes: Slowing a runaway loop is usually better than strengthening the brake.
  - highlight: "Six is information: who has access to which signal. Her example is an electricity meter moved from the cellar to the hall, after which households used noticeably less."
    notes: No rule changed. A number became visible to the person who could act on it. This is the Exceptions Inbox, described in 1999.
  - highlight: Five and four are the rules, and the ability of a system to rewrite its own structure.
    notes: Incentives, permissions, who may change the process.
  - highlight: Three to one are the goal, the paradigm, and the ability to hold a paradigm loosely.
    notes: The higher the lever, the harder the system fights back. She says so plainly.
Source:
  - "[[📰 Leverage Points - Places to Intervene in a System]]"
syl-icon: 🪜
Dashboard_Prefix: LITERATURE NOTE
created: 2025-01-26
updated: 2025-04-29
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## How the essay is built
>
> She tells it as a confession: the list was first scribbled on a flip chart in a meeting where she had lost patience, and she presents it as an invitation to think and not as a law. I like that the most rigorous thing I read this month admits to being a first draft.
>
> ## The twelve, squeezed
>
> I could not hold twelve in my head, so I compressed them. The working version is [[🧭 Leverage points as a ladder]], and the concept is filed under [[🧩 Leverage points]].
>
> | Where | What it is | My week |
> |---|---|---|
> | Bottom | Numbers and physical structure | Dates, scope, headcount |
> | Lower middle | Delays and loop strengths | How long a test takes to tell us anything |
> | Upper middle | Information and rules | Who sees the exception count, and when |
> | Top | Goals and paradigms | *Ship on the 18th* against *be usable on a Tuesday* |
>
> ## What I think she gets right
>
> **The meter in the hall.** Same houses, same price, same people. The only change was where the dial sat. Every product I admire does this: it moves a number to where the decision is made.
>
> **The wrong direction.** Her borrowed observation is that we tend to push the right lever backwards. We respond to a late project by adding people and status meetings, which lengthens the delays that made it late.
>
> ## Where I am less sure
>
> > [!note] The ranking is tidier than the world
> > She says herself the order is loose. My doubt is practical: a product manager cannot reach the top three rungs on a Monday. Telling a team to *change the paradigm* is advice for people with tenure. What I can reach is rung six. I can change **what people see**.
>
> Also, parameters are not always weak. She notes the exception: a number that tips a loop from one regime into another matters a great deal. A load volume that crosses the point where the queue stops draining is a parameter and it is the whole story.
>
> ## What it produced
>
> [[💎 Changing a parameter is the weakest way to change a system]]. First map built the same afternoon.
>
> *Added 29 April:* the reorganisation was announced today as a change to structure. Reading the slide again, most of it is boxes and reporting lines. The goals on the last page are the part to watch.
>
> ## Related notes
>
> - [[🧩 Leverage points]]
> - [[🧭 Leverage points as a ladder]]
> - [[📖 Meadows on dancing with systems]]
>
> ## Reading record
>
> - **Favourite:** yes, one of the few I would hand to someone else

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Leverage Points: Places to Intervene in a System*, the full essay
> - Meadows argues that : the places where we usually intervene (numbers) are the least effective, and that leverage rises through loops, information and rules to goals and paradigms
> - by stating that : parameters leave the governing loops intact, while a change to who knows what, who decides, or what the system is for alters the behaviour of everything below it
