---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Business
  - Science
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
  In 1958 Forrester did something that now looks ordinary and then was not: he wrote down a company as **a set of stocks, flows and delays** and let it run. His model has a retailer, a distributor and a factory. Each holds inventory, each takes a week or several to process an order, ship it and adjust. Then he raises retail sales by a tenth and holds them there.

  The result is the paper. Orders at the distributor rise by more than a tenth, orders at the factory by more again, and factory output overshoots by **several times** the original change before swinging below it. The system takes more than a year to settle. Nobody in the model is foolish. Each level refills its own shelves and the pipeline feeding them, which is prudent, and each reads the orders arriving from below as demand, when they are partly demand and partly somebody else's refill.

  His claim is that **the structure produces the behaviour**. Managers blamed the swings on the market or on seasons, and he shows the same swings appearing with the market held flat.
Permanent_Links:
  - "[[💎 Delays make a sensible reaction look like the wrong one]]"
  - "[[💎 Demand swings grow as they travel away from the customer]]"
Top_Highlights:
  - highlight: A single ten per cent step in retail sales becomes a much larger swing in factory production, months later.
    notes: The core result. The amplification is made inside the chain.
  - highlight: Every level orders to replace what it sold, to rebuild stock, and to fill the longer pipeline, all at once.
    notes: Three sensible reasons that add up to an overreaction.
  - highlight: The oscillation continues long after the original change has stopped.
    notes: A correction arriving after the problem has moved. Meadows again.
  - highlight: Speeding up clerical handling of orders helps less than expected; changing what information each level sees helps more.
    notes: The lever is the rule and the signal, not the effort.
  - highlight: He wants managers to design the information and decision rules of a firm the way an engineer designs a control system.
    notes: Ambitious, and the part that has aged least well.
Source:
  - "[[🔬 Industrial Dynamics - A Major Breakthrough for Decision Makers]]"
syl-icon: 📈
Dashboard_Prefix: LITERATURE NOTE
created: 2025-10-26
updated: 2025-11-02
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. [[Yusuf Demir]] sent this in September with a numbered list of reasons to read it. I got to it on 25 and 26 October.*
>
> ## What he built
>
> - Three levels, each with **a stock and a delay**: time to notice, time to decide, time to ship, time to make.
> - Ordering rules taken from how companies said they ordered.
> - One disturbance, then nothing. He watches what the structure does with it.
>
> ## Why it matters to me
>
> It is the origin of the [[🧩 Bullwhip effect]], forty years before the name. And it is the cleanest case I know of [[💎 Delays make a sensible reaction look like the wrong one]]: the factory manager who adds a shift is right on the day and wrong by the time the shift is trained. I had this from [[📖 Meadows on stocks, flows and delays]] as a principle. Forrester is the worked example, and Meadows worked in his group at MIT, which I had not put together.
>
> For freight it is literal. A forwarder's bookings are orders two or three levels from the shopper. [[💎 Demand swings grow as they travel away from the customer]] is the note this became.
>
> ## My quarrel with it
>
> - **It is a model, and he is very sure of it.** The paper promises that simulation will change management as a profession. Parts of that happened. Most firms still order the way his did.
> - **Nobody in the model talks.** No phone call from the retailer saying the rise is permanent. Real chains have people in them, and some of the damping he wants from better rules comes from a planner who knows another planner.
> - He treats the swing as pure cost. Some of that stock is the system's slack, and I am not sure all of it is waste.
>
> > [!note]
> > Next: the 1997 paper that named the effect, also from Yusuf.
>
> ## Reading record
>
> - **Sent by:** [[Yusuf Demir]], by e-mail, September

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Industrial Dynamics: A Major Breakthrough for Decision Makers*, Harvard Business Review, 1958
> - Forrester argues that : swings in production come from the delays and ordering rules inside a supply chain and not from the market
> - by stating that : a simulated chain of retailer, distributor and factory turns one small, permanent rise in sales into a large and long oscillation upstream, with every level acting sensibly
