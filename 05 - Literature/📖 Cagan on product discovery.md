---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Business
  - Technology
  - Design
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
  - color: "#c026d3"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 📚
    label: SOURCE
    key: Source
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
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
  - color: "#c026d3"
    icon: 🧵
    label: SYNTHESIS
    key: Synthesis
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#c026d3"
    icon: ✨
    label: KEY IDEAS
    key: Top_Highlights
    type: sylvics_highlights
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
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
  - color: "#c026d3"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    notInText: true
  - color: "#c026d3"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 📝
    label: READING NOTES
    key: Literature_Notes
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 🗣️
    label: IN SHORT
    key: In_Short
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Literature_Status: 🟢 Processed
Synthesis: |-
  *Paraphrase, not quotation: the sections of [[📕 Inspired]] on process and discovery, second edition.*

  Cagan's starting fact is that **most product ideas do not work**: about half fail outright, and the ones that succeed take several attempts to get right. The usual way of working hides this until the end. A roadmap of features is agreed, built in order, and tested against customers only once it has shipped, when being wrong is as expensive as it can be.

  His alternative is to split the work. **Discovery** finds out, quickly and cheaply, whether something is worth building. **Delivery** builds it properly. Discovery has to settle four risks before delivery starts: **value** (will customers choose it), **usability** (can they work out how to use it), **feasibility** (can we build it with what we have), and **viability** (does it work for the rest of the business: sales, support, legal, money).

  The instrument is the prototype, which is anything that answers one of those questions for a fraction of the cost of the product.
Permanent_Links:
  - "[[💎 A finished small thing teaches more than an unfinished large one]]"
  - "[[💎 Discovery is cheaper than delivery so do more of it]]"
Top_Highlights:
  - highlight: Roughly half of the ideas on any roadmap will not deliver what was hoped, and the rest need iteration.
    notes: If I believed this in December I would not have published one date.
  - highlight: The four risks are value, usability, feasibility and business viability, and all four are discovery's job.
    notes: I did the first two. Engineering was asked about feasibility in the form of a deadline.
  - highlight: Engineers should be in discovery from the start, because they know what has recently become possible.
    notes: Priya had been saying *bottleneck* since November. I heard it as pessimism.
  - highlight: A prototype exists to learn something specific, and should cost a small fraction of building the real thing.
    notes: The load test was a feasibility prototype. We ran it one week before launch.
  - highlight: For a business product, win a small set of reference customers who are truly using and paying before calling it launched.
    notes: He suggests about six. We had one pilot.
Source:
  - "[[📕 Inspired]]"
syl-icon: 🧭
Dashboard_Prefix: LITERATURE NOTE
created: 2025-03-30
updated: 2025-09-08
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Why I re-read it now
>
> The launch project closed on Friday. I first read *Inspired* in 2020, underlined it heavily, and built the Exceptions Inbox more or less the way it says not to. So this is an audit. For each of his four risks: did I address it **before** building, and with what?
>
> ## The audit
>
> | Risk | His question | What I did | Honest verdict |
> |---|---|---|---|
> | Value | Will they choose to use it? | Kestrel pilot from October | Partly. One customer, and Rafael told me in January the list was too long to be useful. I logged it as feedback. |
> | Usability | Can they figure it out? | Tomasz's designs, tried on the pilot | Mostly. This is the one we did best. |
> | Feasibility | Can we build and run it? | A load test, seven days before the date | **No.** It failed at a third of expected volume. |
> | Viability | Does it work for the business? | Sales had sold the date | Assumed. Support training came late. |
>
> One and a half out of four. See [[📂 Exceptions Inbox general availability]] for what that cost.
>
> ## What he says, underneath the audit
>
> - **Discovery and delivery are different work with different standards.** Discovery wants speed and tolerates rubbish. Delivery wants reliability.
> - **The team owns a problem, not a list.** He wants product, design and engineering deciding together what to build, and being held to an outcome.
> - **Test the riskiest thing first.** Not the thing that is easiest to test.
>
> The skill note is [[♦️ Product discovery]]. On this evidence the score there is generous.
>
> ## Where the book and my job part ways
>
> > [!note] He is describing a company I do not work at
> > Cagan's examples come from the best product companies he has known, told from the inside by the people who won. There is no chapter on what to do when the date was sold before the discovery started, which is a normal Tuesday in business software. He would say that is the organisation's failure and he would be right, and I would still have a date. The book is a description of good conditions more than a method for bad ones.
>
> It is also thin on **evidence**. *About half of ideas fail* is his experience, stated as a rate. I believe it. Hale would ask for the denominator.
>
> ## What I am keeping
>
> 1. **Feasibility is a discovery risk.** A load test in week one, at a volume Nadia chooses.
> 2. **One pilot customer is an anecdote.** I need more than one before I call anything proven.
> 3. **Small and finished.** The pilot taught us more in a month than the specification had in six. The 400-word issue after launch night was short, finished and sent, which is more than the long draft it replaced.
>
> ## What it produced
>
> - [[💎 A finished small thing teaches more than an unfinished large one]]
> - [[💎 Discovery is cheaper than delivery so do more of it]]
>
> Both written today, between sets of revision at the library with Rasmus.
>
> *Added 8 September:* Carrier Scorecards starts today as discovery, with no delivery date attached. First time I have been allowed to do it in the right order. Torres next.
>
> ## Related notes
>
> - [[♦️ Product discovery]]
> - [[📂 Exceptions Inbox general availability]]
> - [[📖 Torres on opportunity trees]]
>
> ## Reading record
>
> - **Times read:** twice

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Inspired* (second edition), the parts on product process and discovery
> - Cagan argues that : because most ideas fail, a team should find out cheaply whether an idea is worth building before it commits to building it well
> - by stating that : value, usability, feasibility and business viability can each be tested with prototypes at a fraction of delivery cost, by a team that includes engineering and design from the start
