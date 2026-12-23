---
AreaType:
  - Spirituality & Meaning
ContentType: Literature
tags:
  - Philosophy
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
  Book five of the [[📕 Meditations]] opens with [[🏛️ Marcus Aurelius]] in bed, not wanting to get up, arguing with himself. It is the least imperial passage in the book. He tells himself that when he rises unwillingly he should remember he is rising to **the work of a human being**, and asks whether he was really made to lie under the covers and keep warm.

  The other voice answers that it is more pleasant there. He does not deny it. He asks whether pleasure is what he exists for, and points at the plants, the birds, the ants, the spiders and the bees, each doing its part in the order of things without complaint. A person has a part too. Rest is necessary, he grants, but nature has set a limit to it, as to eating and drinking, and he goes past the limit in bed while stopping short of it in his work.

  Then the sharpest turn: **you do not love yourself enough**, or you would love your own nature and what it asks of you. Craftsmen wear themselves out at their trade, forgetting to wash or eat. Does he value the common good less than a turner values the lathe?
Permanent_Links:
  - "[[💎 The first hour of the day decides who owns the rest]]"
Top_Highlights:
  - highlight: "\"In the morning when thou risest unwillingly, let this thought be present: I am rising to the work of a human being.\""
    notes: Book 5.1, George Long's translation, public domain. Kept as a quote note.
  - highlight: He lets the lazy voice speak and concedes that it is warmer in bed.
    notes: No pretence that he likes mornings. That is why I trust him.
  - highlight: Rest has a proper measure, like food, and he overshoots it lying down and undershoots it in work.
    notes: He is against excess. He has nothing against sleep.
  - highlight: People who love their craft forget meals for it.
    notes: The comparison is with absorbed work, not with duty. Easy to miss.
  - highlight: Elsewhere he begins the day by expecting to meet meddling, ungrateful and difficult people.
    notes: "Book 2.1. The second morning passage: rehearse the day's friction before it arrives."
Source:
  - "[[📕 Meditations]]"
syl-icon: 🌅
Dashboard_Prefix: LITERATURE NOTE
created: 2025-01-02
updated: 2025-02-24
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *The line in quotation marks is George Long's 1862 wording, which is free to quote. I have written his dash as a colon. The rest is paraphrase.*
>
> ## Why this is the oldest note in the vault
>
> Written on 2 January, a day of leave, before the vault was really in use. I have read a paragraph or two of Marcus most mornings for years and never kept a note on any of it. This passage was the obvious first one, because it is about the first decision of the day and I was about to try to change mine.
>
> ## What he is and is not saying
>
> - **Not:** rise early. He gives no hour.
> - **Not:** discipline is good in itself.
> - **He is saying:** you have a function, as everything does, and the blanket is a small daily vote against it.
> - **And:** the reluctance is normal. An emperor felt it badly enough to write it down.
>
> ## Where I argue with him
>
> 1. The argument from nature is weak for a modern reader. Bees do not choose. I do, and *what a human is for* is exactly the question he treats as settled.
> 2. He treats the pull of bed as a failure of self-love. Some mornings it is dark until eight and I have slept five hours. The Stoic account has no room for a body that is simply short of sleep. Bram has a better theory of rest than Marcus does.
> 3. I tried the stern version in 2023, with five o'clock starts, and it cost a winter. So I read this as an argument about **the first act**, whatever the hour.
>
> ## What it turned into
>
> The first act became a walk. [[🔹 Walk before screens]] is the habit, 2.1 km through Estuary Park before the phone, and the claim behind it is [[💎 The first hour of the day decides who owns the rest]]. [[📖 Graham on maker and manager time]] gave me the working-day version of the same thing a fortnight later.
>
> > [!note] Added 24 February
> > After the worst week of the winter, in which the walk was the first thing to go, I started the walk-first experiment properly. The passage reads differently when you have just seen what the alternative does.
>
> Quote note: [[💬 In the morning when thou risest]].
>
> ## Goes with
>
> - [[🔹 Walk before screens]]
> - [[💬 In the morning when thou risest]]
> - [[🏛️ Marcus Aurelius]]

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Meditations*, book 5.1, with book 2.1 beside it, Long's translation
> - Marcus Aurelius argues that : getting up is the first piece of the work a person exists to do, and that reluctance should be answered and not obeyed
> - by stating that : every creature carries out its own part, rest has a natural measure which comfort exceeds, and someone who valued their own nature would turn to its work as a craftsman turns to a trade
