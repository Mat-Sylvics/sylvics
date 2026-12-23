---
ContentType: Literature
tags:
  - Psychology
  - Logic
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
  Simon starts from a complaint about the *economic man* of the textbooks, who knows every option, can work out what each one leads to, and ranks all the outcomes on one scale. No actual person or firm has that information or that arithmetic. So he asks what a **rational procedure** looks like for a chooser with limited knowledge and limited ability to compute.

  His answer has three moves. First, **simplify the payoff**: sort outcomes into acceptable and not acceptable, without scoring each one. Second, **search in sequence**: options turn up one at a time and looking has a cost. Third, set an **aspiration level** and take the first option that clears it. If acceptable options are easy to find, the level rises. If the search drags, it falls.

  This is [[🧩 Satisficing]], although the word [[🔤 Satisfice]] is not in this paper. He coined it the following year. What the 1955 paper gives is the machinery, and the insistence that this is **not a lapse from rationality**. Given the cost of search, stopping at good enough is the rational thing.
Permanent_Links:
  - "[[💎 Good enough is a rational stopping rule]]"
Top_Highlights:
  - highlight: The chooser of classical theory needs knowledge and computing power that no real organism has.
    notes: His opening objection. A model of choice should fit the chooser.
  - highlight: "Replace a full ranking with a simple test: does this outcome meet the standard or not."
    notes: Turns an impossible sum into a yes or no.
  - highlight: Someone selling a house sets a price they will accept and takes the first offer above it.
    notes: His example. You cannot see next week's offers, so you cannot optimise over them.
  - highlight: "The aspiration level moves: up when good options come easily, down when they do not."
    notes: The part people leave out. The bar is a dial, not a fixed number.
  - highlight: A chess player does not examine every line, only until a satisfactory move is found.
    notes: Expertise as a good stopping rule.
Source:
  - "[[🔬 A Behavioral Model of Rational Choice]]"
syl-icon: 🎚️
Dashboard_Prefix: LITERATURE NOTE
created: 2025-07-27
updated: 2025-08-02
demo: true
AreaType:
  - Home & Environment
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. Quarterly Journal of Economics, 1955. Hard going: set notation, and a writer who assumes you have the textbook he is arguing with.*
>
> ## What I understood
>
> - The paper is about **procedure**. Classical theory describes the best outcome. [[🏛️ Herbert A. Simon]] describes a way of choosing that a person could carry out.
> - The limits are on both sides: what the environment lets you know, and what you can compute.
> - The stopping rule does the work. Without one, search never ends.
>
> ## What I did not
>
> Whether satisficing can always be rewritten as optimising with a search cost added. Economists later said yes. I think he would say that misses it: you do not know the cost of search in advance either.
>
> ## My argument with it
>
> The model is silent on **where the first aspiration level comes from**. In his examples it is given. In my life that is the entire difficulty. The sabbatical fund, the newsletter draft, the roadmap: in each case the search is easy and choosing the bar is hard. Left alone, my bar only moves one way, which is the opposite of what his rule predicts and exactly what [[📖 Housel on enough]] describes.
>
> So I take the mechanism and add a step he does not need: **write the bar down before looking**.
>
> ## Uses this year
>
> - Three laptop options in an afternoon would have been an evening of thirty tabs. Noted for next time something dies.
> - Noor's three comments on a draft are a satisficing rule for editing: fix those, send.
> - Became [[💎 Good enough is a rational stopping rule]], which sits beside [[💎 Enough is a number I have to choose]].
>
> > [!note]
> > Read the same weekend the flat weeks ended, and four days before I asked Katarina for the role. Not unrelated. I had been waiting for a best moment, and there is only a good enough one.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *A Behavioral Model of Rational Choice*, Quarterly Journal of Economics, 1955
> - Simon argues that : a real chooser cannot optimise, and can still be rational by searching until an option meets an aspiration level
> - by stating that : knowledge and computation are limited and search is costly, so a simple acceptable or not test, applied to options as they arrive, with a bar that adjusts to how the search is going, is a sound procedure
