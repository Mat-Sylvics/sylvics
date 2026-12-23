---
ContentType: Literature
tags:
  - Technology
  - History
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
  *Paraphrase, not quotation: the whole essay, [[📰 As We May Think]], with most attention on its last third.*

  In the summer of 1945 the man who had organised American wartime research asked what scientists should do next. His answer: make the **record** of human knowledge usable. Publication had outrun anyone's ability to find what was already known, and the bottleneck was not storage but **selection**. Libraries file each item in one place under one heading. The mind does not work like that. It moves from one thing to the next by **association**.

  So he imagines a desk he calls the memex, holding a private library on microfilm, where the owner can join any two items so that calling up one calls up the other. A chain of joined items is a **trail**. Trails can be named, kept, and handed to a friend, and he foresees people whose trade is making them.

  The machinery was wrong in every detail. The idea is the page I am typing on.
Permanent_Links:
  - "[[💎 An idea is found by what it connects to and not by where it is filed]]"
Top_Highlights:
  - highlight: The problem is no longer producing or storing knowledge; it is finding the relevant piece again.
    notes: Written before the photocopier. My 2021 document of one page per year was this problem at small scale.
  - highlight: An index puts each item in one place, and to find it you must retrace the path of headings. The mind jumps sideways.
    notes: The whole case against deep folders in two sentences.
  - highlight: In the memex, two items are tied together so that either one leads to the other, and a sequence of ties is a trail.
    notes: A wikilink. A map note is a trail with a title.
  - highlight: A trail can be given to someone else and slotted into their own machine.
    notes: The part we still do badly. My links are private.
  - highlight: He expects the essential human work, the mature and creative kind, to stay with people; the machine takes the repetitive part.
    notes: He is careful here. The essay is less starry-eyed than its reputation.
Source:
  - "[[📰 As We May Think]]"
syl-icon: 🧵
Dashboard_Prefix: LITERATURE NOTE
created: 2025-01-25
updated: 2025-01-26
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The essay in three parts
>
> **1. The situation.** Science has been organised for war and now has to choose a peacetime purpose. Research is piling up faster than it can be read. He mentions Mendel, whose work on heredity sat unread for a generation because it never reached the people who could use it.
>
> **2. The gadgets.** Long passages on dry photography, microfilm small enough to put an encyclopaedia in a matchbox, a machine that types from speech, calculators that do logic. Charming, and mostly wrong, and beside the point.
>
> **3. The memex.** A desk with slanted screens, a keyboard, levers. You consult your books and papers on it. Then the essential feature: **associative indexing**. His worked example is someone curious about why a short Turkish bow outperformed the English longbow. He pulls up an encyclopaedia article, joins it to a history, branches off into the physics of elasticity, adds a page of his own notes, and years later can run the whole trail again for a friend in a few minutes.
>
> ## What I think is the real claim
>
> Not *machines will store everything*. It is that **the route between two ideas is itself worth keeping**. Filing preserves items. A trail preserves a thought.
>
> That finished a permanent note I had half written after Matuschak: [[💎 An idea is found by what it connects to and not by where it is filed]].
>
> ## Arguments with a man from 1945
>
> > [!note] Trails do not think for you
> > Bush assumes that if the trail exists, understanding follows. I have three dead systems full of links that say otherwise. A link without a sentence saying *why* these two things belong together is just a second filing scheme. He does let his user add a comment to the trail; that small detail is carrying more weight than he gives it.
>
> - His user is a lone professional man at a desk. There is no sense of notes as something written badly at 06:30 on a tram.
> - He solves **selection** and says nothing about **forgetting**. A trail I never walk again is a folder.
>
> ## Afterwards
>
> Watched the highlights of [[🎬 The Mother of All Demos]] this evening. Engelbart read this essay as a young man and spent twenty years building it. Twenty-three years from essay to demo. Seeing a link followed on a screen in 1968 is stranger than reading about a microfilm desk.
>
> On the map: [[04. 🗃️ Notes & Writing]]. The modern statement of the same rule is in [[📖 Matuschak on evergreen notes]].
>
> ## Reading record
>
> - **Section read:** Whole essay; sections 6 to 8 twice

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *As We May Think* (1945), mainly the sections on the memex
> - Bush argues that : the record of knowledge has become useless without a new way to select from it, and that selection should follow association, as the mind does, and not an index
> - by stating that : a personal machine could tie any two items together into lasting trails, which could be named, replayed and shared, so that the path between ideas is stored along with the ideas
