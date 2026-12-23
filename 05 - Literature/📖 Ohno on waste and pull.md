---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Business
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
  [[🏛️ Taiichi Ohno]] wrote a short, stubborn book about one idea: **make only what the next step has taken.** Everything else follows from it. A factory that forecasts and pushes will always make too much of something, and he ranks that above every other waste, because overproduction hides the rest. Stock covers for the broken machine, the bad part, the late supplier. Take the stock away and the problems stand in the open, which is the point.

  The two supports he names are **just-in-time** and what gets translated as *autonomation*: a machine, or a person, that stops when something is wrong instead of producing defects at speed. The signal that carries the pull is the [[🔤 Kanban]], a card that travels back up the line and authorises exactly one more batch. He says he took the idea from the American supermarket, where the shelf is refilled because a customer emptied it.

  The method for a problem is to **ask why five times**, until the answer is a cause and not a culprit. That is the part I already believed. The part that changed my mind was the order of his wastes.
Permanent_Links:
  - "[[💎 Local efficiency can lower the output of the whole]]"
  - "[[💎 An exception is information about the process and not a nuisance in it]]"
  - "[[💎 Pull beats push when the downstream step knows more]]"
Top_Highlights:
  - highlight: Making more than the next step needs is the worst waste, because it buries every other problem under inventory.
    notes: The sentence I read with a temperature and did not forget. A busy team is not evidence of anything.
  - highlight: The later process goes to the earlier one and takes what it needs; the earlier one makes only the replacement.
    notes: The definition of pull. The knowledge sits downstream, so the decision should too.
  - highlight: Any worker can stop the line, and a stopped line is treated as a finding.
    notes: An exception as information. He built a factory on that.
  - highlight: Ask why five times and the fifth answer is usually a rule or a missing check, not a person.
    notes: We ran the launch retro this way without calling it that.
  - highlight: He designed for slow growth and many variants, where large batches stop being cheap.
    notes: The book is partly an argument with mass production and its love of the full warehouse.
Source:
  - "[[📕 Toyota Production System]]"
syl-icon: 🏭
Dashboard_Prefix: LITERATURE NOTE
created: 2025-10-19
updated: 2025-10-24
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. Read in bed, 13 to 18 October, signed off sick for the first three days.*
>
> ## The argument, in order
>
> 1. **Start from the customer and count backwards.** The final step knows what was sold. Each earlier step only needs to know what the next one took.
> 2. **Small batches, levelled.** If the last step takes evenly, the steps before it are not whipped about.
> 3. **Make problems visible.** Lower the stock until something breaks, fix that, lower it again.
> 4. **Stop on a defect.** Never pass a problem forward to be found later at higher cost.
> 5. **Find the cause.** Five whys.
>
> ## Where I disagree
>
> He writes as if every waste can be seen from the floor. In software **the inventory is invisible**: half-built features, a queue of unreviewed work, a list of open exceptions. Nobody trips over it. My dispatchers at the pilot had 214 open items each before nine and no shelf to show it.
>
> He is also harder on slack than I am. A system with no buffer is brittle, and my newsletter is named after the opposite instinct. I think the reconciliation is that he removes *stock* and keeps *capacity*: his people stop and help. That is slack, held as time instead of as parts.
>
> ## What I took
>
> - [[💎 Local efficiency can lower the output of the whole]]: a team that is always producing is making inventory for someone. Same finding as [[📖 Goldratt on local optima]], reached from the other end of the factory.
> - [[💎 An exception is information about the process and not a nuisance in it]]: the stopped line.
> - [[💎 Pull beats push when the downstream step knows more]]: we push every exception at the dispatcher. They would rather ask for five.
> - Concept written up as [[🧩 Pull systems]].
>
> > [!note]
> > For the scorecards work: a carrier score that nobody downstream asked for is overproduction with a chart on it.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Toyota Production System: Beyond Large-Scale Production*, Taiichi Ohno, English edition 1988
> - Ohno argues that : production should be pulled by what the next step has actually used, and that making anything beyond that is the worst waste
> - by stating that : excess stock hides defects, breakdowns and bad plans, while a card passed upstream and a line that stops on a fault bring them into view where they can be traced to a cause
