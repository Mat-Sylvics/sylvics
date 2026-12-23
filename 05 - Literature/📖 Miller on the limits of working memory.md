---
AreaType:
  - Personal Growth
ContentType: Literature
tags:
  - Psychology
  - Design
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
  Two different limits share this paper, and most people who cite it merge them. The first is **absolute judgement**: ask someone to label tones by pitch, or points by position on a line, and they manage about six or seven categories before errors climb. Miller measures this as channel capacity in bits. Add a second dimension and people distinguish more in total, though less finely on each.

  The second is the **span of immediate memory**: how many items you can repeat back after one hearing. That also comes out near seven. But here the unit is not information. People hold about as many words as digits, although a word carries far more. What is limited is the number of **chunks**, and a chunk is whatever you have learned to treat as one thing.

  That opens the escape route he calls **recoding**: regroup the input into bigger familiar units and the same span holds more. His example is a colleague who learned to read strings of binary digits as larger numbers and could then repeat back about forty.

  He ends by doubting his own title. The sevens may be a coincidence.
Permanent_Links:
  - "[[💎 Working memory holds a handful of things so the list must hold the rest]]"
Top_Highlights:
  - highlight: People can sort a one-dimensional stimulus into about seven categories reliably, and not many more.
    notes: "The judgement limit. Relevant to severity scales: nobody uses nine levels."
  - highlight: Memory span is fixed in chunks and nearly indifferent to how much each chunk contains.
    notes: The real finding. See the fact note.
  - highlight: Recoding into larger units is how the limit is stretched, and it takes learning.
    notes: Training is recoding. An expert dispatcher sees a pattern where I see twelve rows.
  - highlight: Using several dimensions at once raises the total you can tell apart.
    notes: An argument for showing type, age and customer together and not a single ranked score.
  - highlight: He treats the recurrence of seven with open suspicion.
    notes: A scientist declining to oversell his own headline.
Source:
  - "[[🔬 The Magical Number Seven, Plus or Minus Two]]"
syl-icon: 🧠
Dashboard_Prefix: LITERATURE NOTE
created: 2025-08-03
updated: 2025-08-09
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. Psychological Review, 1956. It began as a talk and reads like one: he opens by saying a number has been following him about.*
>
> ## Why I read it
>
> To argue for a shorter exception list. Rafael's dispatchers at the pilot opened the day with **214** items each. I wanted something better than *that seems like a lot*.
>
> ## What it does and does not give me
>
> It does **not** say a list should have seven things on it. A list is on a screen and does not have to be held in the head, which is the point of a list. [[💡 Miller's seven counted chunks, not items]], and he was half joking about the number. Later work puts the span of unrehearsed memory lower, nearer four.
>
> What it does give me:
>
> - **The comparison is the bottleneck.** To triage, a dispatcher holds several exceptions in mind at once to decide which is worst. That set is small. Past it they are not triaging, they are scrolling.
> - **Chunking is the design question.** Twelve late containers on one vessel are one thing, if we present them as one thing. Grouping is recoding done by the software.
> - **Experts chunk differently.** A first-week dispatcher and a ten-year one do not see the same screen.
>
> ## Where I part from him
>
> He writes as though the limit is a property of the person. In a control room it is also a property of **the morning**: phones, a driver at the desk, a customer on hold. Nobody measures span under that. I would guess three.
>
> ## Where it went
>
> - [[🧩 Working memory limits]], the concept note.
> - [[💎 Working memory holds a handful of things so the list must hold the rest]].
> - The argument section of [[🔍 Exceptions digest by e-mail]]: five things at 07:00.
> - Sits oddly well next to [[📖 Matuschak on evergreen notes]]: a note title that states a claim is a chunk.
>
> ## Where it meets the Inbox
>
> **One line for the spec:** the product should do the chunking, so the dispatcher does not have to.
>
> - Group by cause before listing by time.
> - Never ask for a comparison across more than a handful of groups.
> - Let the digest carry the top five, and the full list carry the rest.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *The Magical Number Seven, Plus or Minus Two*, Psychological Review, 1956
> - Miller argues that : both our ability to judge along one dimension and our immediate memory are limited to a small number of units
> - by stating that : the memory limit counts chunks and not information, so that recoding material into larger familiar units lets the same span carry far more
