---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Science
  - Business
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
  *Paraphrase, not quotation: chapters 1 and 2 of [[📕 Thinking in Systems]].*

  A **stock** is whatever has piled up: water in a bath, money in an account, tickets in a queue. It can only change through its **flows**, what comes in and what goes out, and it changes at the speed of those flows and no faster. That is why stocks are slow, and why they act as the memory of a system. A bath does not empty because you have decided it should.

  The second chapter adds **delay**. When the person steering a stock sees its level late, and their correction also arrives late, the level overshoots and swings. Her car dealer orders against last month's sales and ends up with a full lot and then an empty one. The uncomfortable part: reacting *faster* made the swings worse in her model, and waiting longer calmed them.

  For me this is the backlog. Sorting it is not draining it.
Permanent_Links:
  - "[[💎 A backlog is a stock and only the outflow shrinks it]]"
  - "[[💎 Delays make a sensible reaction look like the wrong one]]"
Top_Highlights:
  - highlight: A stock changes only through its flows, however urgently anyone wants it to change.
    notes: The sentence I would put above the roadmap. Chapter 1.
  - highlight: A stock can be raised by slowing the outflow as well as by increasing the inflow, and the two feel very different to the people involved.
    notes: We only ever talk about intake. Nobody discusses how fast things leave.
  - highlight: Stocks let inflow and outflow run at different rates for a while, which is what makes them buffers.
    notes: A backlog is useful for exactly this reason, and dangerous for the same one.
  - highlight: In the dealership model, shortening the reaction time made the oscillation larger.
    notes: Chapter 2. The opposite of every instinct I have in a bad week.
  - highlight: Which loop dominates can change over time, so the same structure behaves differently in different years.
    notes: A team that felt fine at twenty tickets a week is a different system at sixty.
Source:
  - "[[📕 Thinking in Systems]]"
syl-icon: 🛁
Dashboard_Prefix: LITERATURE NOTE
created: 2025-01-12
updated: 2025-06-19
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## What she says, as I would explain it to Sam
>
> Chapter 1 builds everything from a bathtub. Tap, drain, water level. The level is the **stock**, the tap and drain are **flows**, and the only way to move the level is through one of them. She then makes three points that I had never put into words:
>
> 1. **Stocks change slowly**, even when flows change at once. Turn the tap off and the bath is still full.
> 2. **A stock is a buffer.** It lets the inflow and the outflow disagree for a while, which is why warehouses, bank balances and backlogs exist at all.
> 3. **We watch inflows more than outflows.** A level rises just as surely when less drains away.
>
> Then feedback. A **balancing loop** pushes a stock toward a target (a thermostat, a coffee cooling to room temperature). A **reinforcing loop** feeds on itself (interest, a population, a rumour). Most of the interesting behaviour comes from the two acting on the same stock.
>
> ## Chapter 2: the zoo, and the one animal I recognised
>
> Her dealership has a stock of cars, customers taking them away and a manager ordering more. Add three ordinary delays: she averages sales before believing a change, she does not order the whole shortfall at once, and the factory takes time to deliver. The inventory starts to **oscillate**, and nobody in the story has done anything foolish.
>
> > [!note] The part I argued with
> > She shows that a quicker reaction amplifies the swing and a slower one damps it. I believe the model. I do not believe it is a licence to wait: in her example the delivery delay is fixed. When a delay can be *shortened* (a test that reports in an hour and not a week), shortening it is better than out-waiting it. She would probably agree. The chapter does not say so.
>
> ## Where it lands for me
>
> - The Exceptions Inbox backlog is a bath with a wide tap. Every prioritisation meeting rearranges the water. See [[🧩 Stocks and flows]] for the diagram.
> - My own reading list, same shape. Fifty books planned for 2023 was an inflow number.
> - Training is a delayed stock too: Bram's programme pays out weeks after the work.
>
> ## What came out of it
>
> - [[💎 A backlog is a stock and only the outflow shrinks it]]
> - [[💎 Delays make a sensible reaction look like the wrong one]]
> - One line in the ideas folder the same Sunday: *draw the backlog as a bathtub*. It turned into an issue in June.
>
> More on the author in [[🏛️ Donella Meadows]]. The second half of the book is in [[📖 Meadows on why systems surprise us]].
>
> ## Came Back To It
>
> - **19 June 2025:** Issue 42 went out this morning. The whole argument is this note with the bathtub drawn properly.
> - **9 February 2025:** Reread chapter 2 after the first Goldratt note. The dealership and the factory are the same story told by two temperaments.
> - **19 January 2025:** Added the pointer to the second note.
>
> ## Reading record
>
> - **Section read:** Chapters 1 and 2

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Thinking in Systems*, chapters 1 and 2
> - Meadows argues that : the behaviour of a system comes from its stocks, its flows and the delays in its feedback, not from the events on its surface
> - by stating that : a stock moves only through its flows and never faster than they allow, and that a delayed correction produces overshoot and oscillation even when every decision in the loop is reasonable
