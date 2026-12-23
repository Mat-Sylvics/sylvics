---
ContentType: Literature
tags:
  - Psychology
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
  The chapter that mattered is the third one. Housel tells the stories of two men who had hundreds of millions, reputations and freedom, and risked all of it for more money they had no use for. Both were ruined. His reading is that neither was short of intelligence. They had **no sense of enough**. For him the hardest skill with money is neither earning nor investing. It is getting the goalpost to stop moving.

  He gives the mechanism. Satisfaction is result minus expectation, and expectation rises with every result, so the gap never closes on its own. Comparison makes it worse because the ladder has no top: whoever you measure against is measuring against someone above them. The only exit is to stop playing, and that has to be decided. It does not arrive.

  The rest of the book circles the same point from other sides. Wealth is the money you did **not** spend and so cannot be seen. The best thing it buys is control over your own time. And some things are not worth risking at any price, because they cannot be bought back: he lists reputation, freedom, family, being wanted.
Permanent_Links:
  - "[[💎 Enough is a number I have to choose]]"
Top_Highlights:
  - highlight: The goalpost moves each time you approach it, unless you fix it yourself.
    notes: The whole note. In my words, as is everything here.
  - highlight: There is no winning the comparison game, because the ceiling is always someone else's floor.
    notes: Applies to subscriber counts as neatly as to salaries.
  - highlight: Never risk what you have and need for what you do not have and do not need.
    notes: His test for a bet. I use it for a decision about time.
  - highlight: The highest return money pays is the ability to choose what you do with a day.
    notes: Seneca with a brokerage account.
  - highlight: Saving does not need a purpose. It buys room for whatever you could not predict.
    notes: Half agree. See below.
Source:
  - "[[📕 The Psychology of Money]]"
syl-icon: 🪙
Dashboard_Prefix: LITERATURE NOTE
created: 2025-04-06
updated: 2025-04-13
demo: true
AreaType:
  - Finances
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. Read 31 March to 11 April. This note was written halfway through, on a Sunday, after the chapter on enough. The later chapters added detail and did not change it.*
>
> ## Where I was when I read it
>
> The sabbatical fund stood at a little over ten thousand with the bonus in. The target was **18,000**, and I had started asking, in the shower, whether 25,000 would be safer. Nothing had changed except that the number had come nearer.
>
> ## What the book did
>
> It named the move. I was not doing arithmetic, I was shifting a goalpost. So I wrote [[🕯️ How much is enough for a year off]] the same week, and the value [[🧭 Enough]] followed on 12 April.
>
> ## Three things I hold from it
>
> - **Enough is chosen.** No sum announces itself as sufficient. Hence [[💎 Enough is a number I have to choose]].
> - **The number needs a reason attached**, or it will be renegotiated by whichever mood I am in.
> - **Room for error is part of the plan**, not a sign the plan is timid.
>
> ## Where I do not follow him
>
> 1. He says to save without a goal. For me a fund with no purpose has no ceiling either, and that is the disease he has just described. My saving works *because* it is for something with a date.
> 2. The book is a string of short essays and anecdotes about very rich men. The stories are vivid and prove little. A rating of 79 is about right.
> 3. *Enough* is easier to preach from above it. He more or less admits this.
>
> ## Connects to
>
> - [[📖 Simon on satisficing]], read later: an aspiration level is a goalpost, and his adjusts in both directions. Mine needed writing down.
> - The Sunday money check, which is where the urge to raise the target would have been acted on.
>
> > [!note]
> > A personal log. Not advice to anyone, including future me.
>
> ## The sum
>
> Written in the margin on 6 April, kept here so I can see what I thought then:
>
> - Target: **18,000**. Reason: six months of expenses.
> - Temptation: 25,000. Reason: none I could write in a sentence.
> - Rule: the number changes only if the *reason* changes, and only on paper.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *The Psychology of Money*, Morgan Housel, 2020, chiefly the chapter on never having enough
> - Housel argues that : the central skill with money is deciding what is enough and holding to it
> - by stating that : expectations rise with results and comparison has no upper limit, so without a chosen stopping point people risk what they need for what they do not
