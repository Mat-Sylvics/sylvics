---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Art
  - Design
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
  Zinsser's diagnosis of bad non-fiction is one word, **clutter**: the unnecessary word, the long word that is no better than the short one, the phrase that announces what is about to be said, the qualifier that hedges a claim the writer has not decided to make. His cure is to strip every sentence to its cleanest components, and he is specific about what goes. Adverbs that repeat the verb. Prepositions hung on verbs that do not need them. Inflated phrases where a single short word would do.

  The part that goes deeper than style is his account of where clutter comes from. **Clear writing follows from clear thinking**, and a muddled sentence usually means the writer does not yet know what they want to say. So revision is how the thinking gets finished, and it would be wrong to call it polish. He says plainly that writing is hard, that a clear sentence is no accident, and that rewriting is where most of the work happens.

  Two more ideas I kept. The reader is someone with a short attention span and many other things to do, who owes the writer nothing. And the writer's real product is **themselves**: readers stay for a person, so the stripped sentence should still sound like someone.
Permanent_Links:
  - "[[💎 Writing is how I find out whether I understand]]"
  - "[[💎 Clutter is a failure of thinking before it is a failure of style]]"
Top_Highlights:
  - highlight: Most first drafts can lose half their words and say more.
    notes: His claim. I tested it on issue 50 and got to about a third.
  - highlight: "Clutter is a symptom: the fog is in the head before it is on the page."
    notes: The thought that became a permanent note.
  - highlight: He marks surplus words by bracketing them, so the writer can see the sentence stand without them.
    notes: A teaching trick I now use on my own drafts before Noor sees them.
  - highlight: The opening must earn the next sentence, and that one the next.
    notes: He calls it the lead. Mine was usually three paragraphs in.
  - highlight: "Simplifying is not flattening: the voice has to survive the cuts."
    notes: The limit on the method, and he states it himself.
Source:
  - "[[📕 On Writing Well]]"
syl-icon: ✂️
Dashboard_Prefix: LITERATURE NOTE
created: 2025-11-09
updated: 2025-11-20
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. Bought at Folio Books, read 27 October to 8 November. I skipped the chapters on sports and travel writing.*
>
> ## What I was doing wrong
>
> I had been editing for **length**. Zinsser edits for **decision**. A sentence with *somewhat*, *arguably* and *in some ways* is not too long. It is undecided. Cutting the words forces the question of whether I believe it.
>
> ## His method as I now run it
>
> 1. Draft without stopping.
> 2. Leave it a day.
> 3. Bracket everything that does no work: throat-clearing, repeated ideas, adverbs, the sentence explaining the previous sentence.
> 4. Read it aloud without the bracketed words.
> 5. Put back only what is missed.
>
> > [!note] The finding
> > On three drafts in a row the same thing came out in brackets: **the entire first paragraph**. I had been warming up in public. That is [[📝 Issue 51 - Cut the first paragraph]].
>
> ## Where I differ
>
> - **He is suspicious of every qualifier.** I write about statistics. Some of my hedges are the content: *probably*, *about*, *in this sample*. An interval is not clutter. His rule needs an exception for uncertainty that has been measured.
> - **Plain is a style too.** His own prose is plain in a particular mid-century American way, and it is a taste. Dressed up as a law, it would flatten writers I like.
> - **He says to write for yourself.** Half right. I write for one reader I can picture, which is usually Noor with a pen.
> - The later chapters on specific forms have dated. The first seven have not.
>
> ## Where it went
>
> - [[💎 Clutter is a failure of thinking before it is a failure of style]], new.
> - [[💎 Writing is how I find out whether I understand]], which I already had from [[📖 Bacon on studies]] and which Zinsser turns from a remark into a procedure.
> - The strategy section of [[♦️ Writing clearly]] now names him.
> - Next: reread Orwell's essay, which he leans on. See [[📖 Orwell on stale language]].
>
> ## Editing checklist
>
> - **Done:** Bracket the first paragraph and read the piece without it
> - **Done:** Strike every adverb that repeats its verb
> - **Done:** Keep hedges only where the uncertainty is real and stated
> - *Still open:* Read the last sentence: does it end, or does it summarise

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *On Writing Well*, William Zinsser, the opening chapters on simplicity, clutter and rewriting
> - Zinsser argues that : good non-fiction is made by removing everything that does no work, and that this is an act of thinking
> - by stating that : clutter comes from not knowing what one means, the reader has no patience to spare, and rewriting is where a sentence is made clear while keeping the writer's own voice
