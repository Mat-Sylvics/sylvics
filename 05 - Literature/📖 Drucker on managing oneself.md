---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Business
  - Productivity
  - Psychology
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
  Drucker's premise is that a working life now lasts longer than most employers and nobody else will manage it, so each person has to know a few things about themselves that used not to matter. He frames them as questions.

  **What are my strengths?** He thinks most people are wrong about this and offers a method: whenever you make an important decision, write down what you expect to happen, and compare a year later. Do this for a few years and the pattern shows where you are strong, and where you have no ability at all and should stop trying.

  **How do I perform?** People take in information as readers or as listeners, and few are both. They learn by writing, by talking, by doing. They work best alone or with others, as decision-maker or as adviser. He says not to try to change this, only to work harder at the way you already work.

  **What are my values?** His test is whether you can face the person in the mirror. **Where do I belong**, given the three answers. **What should I contribute**: something that matters, with results that can be measured, a year or two out.

  And a duty: tell the people you work with how you work, and learn how they do.
Permanent_Links:
  - "[[💎 Knowing how I work is part of the job]]"
Top_Highlights:
  - highlight: Write down what you expect from each key decision and check it months later.
    notes: He calls it feedback analysis. My decision notes already hold the prediction. I had not been going back.
  - highlight: Some people are readers and some are listeners, and briefing one in the other's mode fails.
    notes: His examples are heads of state. Mine is a first month with a new manager.
  - highlight: Put effort into strengths. Going from poor to mediocre costs more than going from good to excellent.
    notes: Half agree. See the objection.
  - highlight: A conflict of values with an organisation is a reason to leave, however well you perform there.
    notes: Quietly the most radical line in it.
  - highlight: Most friction between colleagues comes from not knowing how the other works, and saying so removes it.
    notes: The practical core. Costs one slightly awkward conversation.
Source:
  - "[[📰 Managing Oneself]]"
syl-icon: 🧰
Dashboard_Prefix: LITERATURE NOTE
created: 2025-09-07
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. Harvard Business Review, 1999. Leona recommended it at the lunch in July. I read it on 6 and 7 September, the same weekend as Emerson, which was a useful pairing: one man telling me to trust myself, the other telling me to check.*
>
> ## Answering his questions, as honestly as a Sunday allows
>
> - **Reader or listener?** Reader, completely. I think in writing and decide badly in a meeting I was not sent the document for.
> - **How do I learn?** By writing it out. This vault is the evidence.
> - **Alone or with others?** Alone for the thinking, with one trusted person for the checking. For years that was Priya.
> - **Decision-maker or adviser?** I had always said adviser. The launch slip in February says otherwise: I made that call against a room.
> - **Strengths, by his method?** I cannot say yet. Nine decision notes this year, each with an expected outcome, and I have reviewed three.
>
> ## What it changed
>
> The first weeks with Katarina were stiff, and I had put it down to temperament. Reading this I saw a simpler explanation: **I had never told her how I work**, and had not asked how she does. I had been sending long documents and waiting. So I asked. This is [[💎 Knowing how I work is part of the job]], and it counts as practice under [[♦️ Hard conversations]], though it turned out not to be hard.
>
> It also gave the promotion case a spine. [[📂 Promotion case for Group Product Manager]] had been a list of things shipped. Drucker's *what should I contribute* turned the last section into a statement of what I intend, with a date.
>
> ## Objections
>
> 1. **Strengths only is a senior person's luxury.** He says not to waste effort on weak areas. But a promotion is granted or refused on gaps, and somebody has to tell you what they are.
> 2. **Reader or listener is too neat.** It is a useful first cut and I would not defend it as psychology.
> 3. **He assumes you can move.** *Where do I belong* presumes options. Plenty of people know exactly how they work and have one employer in reach.
> 4. The mirror test is good, and unfalsifiable.
>
> > [!note] Added 16 November
> > Two gaps were named on Friday. Objection one stands. I am not going to treat them as someone else's opinion of my strengths. They go in the plan for 2026.
>
> See also [[📖 Hamming on important problems]], read three weeks later: Drucker asks how I work, Hamming asks on what.
>
> ## To do from this
>
> - **Done:** Ask Katarina whether she prefers a document first or a conversation first
> - **Done:** Tell her that I think in writing and decide badly without a pre-read
> - *Still open:* Go back to this year's decision notes and compare expected with actual
> - **Done:** Rewrite the last section of the case as a contribution with a date

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Managing Oneself*, Harvard Business Review, 1999
> - Drucker argues that : knowledge workers must understand their own strengths, ways of working and values, and take responsibility for placing themselves
> - by stating that : most people misjudge what they are good at, that performance depends on working in one's own mode, and that telling colleagues how one works removes most of the friction between them
