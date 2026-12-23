---
AreaType:
  - Personal Growth
ContentType: Literature
tags:
  - Philosophy
  - Literature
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
  One page, written four hundred years ago, and it contains most of what I believe about reading. [[🏛️ Francis Bacon]] says studies serve three ends: **delight**, in private; **ornament**, in conversation; and **ability**, in judging and arranging business. Each has its excess. Too much time in study is sloth, too much display is affectation, and judging everything by the rules of books is the humour of a scholar. Learning has to be trimmed by experience, as a plant by pruning.

  Then the instruction on how to read: not to contradict, not to believe and take for granted, not to find talk, but **to weigh and consider**. And the sorting of books into those to be tasted, those to be swallowed, and the few to be chewed and digested, which gives permission to read most things in parts and without guilt.

  The sentence I came for is the one about the three activities. Reading fills a person, conversation makes them quick, and **writing makes them exact**. He follows it with the cost of skipping each: write little and you need a great memory, confer little and you need a ready wit, read little and you need much cunning to seem to know what you do not.
Permanent_Links:
  - "[[💎 Writing is how I find out whether I understand]]"
Top_Highlights:
  - highlight: "\"Reading maketh a full man; conference a ready man; and writing an exact man.\""
    notes: 1625 text, public domain, checked. My favourite sentence about work of any kind.
  - highlight: "\"Some books are to be tasted, others to be swallowed, and some few to be chewed and digested.\""
    notes: Also his words. The best defence of abandoning a book that I know.
  - highlight: Read to weigh and consider, and neither to refute nor to swallow.
    notes: The stance a literature note is supposed to take.
  - highlight: Clever people despise study, simple people admire it, wise people use it.
    notes: Use is the test. A note that changes nothing was only admired.
  - highlight: Each kind of study mends a particular weakness of mind, as an exercise mends a part of the body.
    notes: Mathematics for a wandering attention, he says. I am taking statistics for much the same reason.
Source:
  - "[[📰 Of Studies]]"
syl-icon: 🖋️
Dashboard_Prefix: LITERATURE NOTE
created: 2025-03-01
updated: 2025-11-09
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Public domain. Two sentences quoted from the 1625 edition of the Essays, in modernised spelling. The rest is paraphrase. Read on the evening of 28 February in ten minutes and written up the next morning.*
>
> ## Why a page from 1625
>
> Because the vault is built on its middle sentence and I had never read the essay it comes from. I knew the line as a slogan. In context it is one step in a tight argument about **what each activity is for**.
>
> ## The three, as I use them
>
> | Bacon | Here | What it gives |
> |---|---|---|
> | Reading | Source notes | Fullness: material |
> | Conference | Noor's comments, a reply from a reader, a retro | Readiness: being able to answer |
> | Writing | Literature and permanent notes, the newsletter | Exactness: knowing what I mean |
>
> The third row is the one that I had only half understood. *Exact* is the right word. I can hold a view for years without noticing the hole in it, and a hundred written words will find the hole by the second sentence. That is [[💎 Writing is how I find out whether I understand]], the first permanent note I marked as mature. The belief sits in its own note.
>
> ## A small disagreement
>
> He ranks. Books are for digesting or for tasting, and he lets *some* be read by deputy, in extracts made by others, which he then calls flashy things like distilled waters. I rely on summaries more than he would approve of, and so does anyone with a job. I think the modern rule is: **a summary is fine for deciding whether to read, and worthless as a substitute for having read.**
>
> A larger one: he says nothing about forgetting. A full man leaks. See [[📖 Ebbinghaus on forgetting]], which I read in April, for what happens to all that fullness in a fortnight.
>
> ## Kept
>
> - The quote note [[💬 Reading maketh a full man]].
> - Permission, from an essayist with no doubts about his own seriousness, to taste.
>
> > [!note] Added 9 November
> > Zinsser is this sentence expanded to a book: [[📖 Zinsser on clutter]]. He supplies the method and Bacon the reason.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Of Studies*, from the 1625 edition of the Essays
> - Bacon argues that : study is for use, and that reading, conversation and writing each do a different job that the others cannot do
> - by stating that : reading supplies matter, discussion makes it available at speed, and writing forces precision, and that books deserve different depths of attention according to their worth
