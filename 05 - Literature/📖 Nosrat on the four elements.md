---
AreaType:
  - Health
  - Recreation
ContentType: Literature
tags:
  - Art
  - Science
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
  The book's claim is in its title. Nosrat says that good cooking in any tradition comes down to handling **four elements**, and that someone who understands them can cook without a recipe. *Salt* makes food taste more of itself. *Fat* carries flavour and decides texture: crisp, flaky, tender, creamy. *Acid* balances, and brightens what salt and fat have made heavy. *Heat* determines what the food becomes, and the cook's job is to get the surface and the inside done at the same moment.

  Each gets a long chapter of explanation before any recipe appears, and the explanations are about **why**. Salt takes time to travel into meat, so salting well in advance does something that salting at the table cannot. Pasta water should be far saltier than seems reasonable, because it is the only chance to salt the pasta from within. Acid can come from many sources and a dish usually wants more than one. Gentle heat and fierce heat are different tools, and most disappointing food was cooked with the wrong one.

  Behind it all is one habit: **taste, adjust, taste again**. She is teaching judgement and offers the recipes in the second half as practice pieces.
Permanent_Links:
  - "[[💎 Standardising the boring part is what frees the interesting part]]"
Top_Highlights:
  - highlight: Salt early, and from within, so that the salt has time to move through the food.
    notes: The change I made the same week. Chicken salted the night before is a different bird.
  - highlight: If a dish tastes flat and salt has not fixed it, it probably wants acid.
    notes: The most useful single diagnostic in the book.
  - highlight: Choose the fat for the cuisine and the texture, since it sets the direction of the whole dish.
    notes: Olive oil or butter is a decision. I had been treating it as a habit.
  - highlight: Heat is about matching the speed of the outside to the speed of the inside.
    notes: Why my tray-bake vegetables were either pale or burnt.
  - highlight: A recipe is a record of someone else's adjustments, so taste at every stage and make your own.
    notes: The licence to improvise, with instructions.
Source:
  - "[[📕 Salt, Fat, Acid, Heat]]"
syl-icon: 🧂
Dashboard_Prefix: LITERATURE NOTE
created: 2025-08-16
updated: 2025-08-23
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. A birthday present from [[Emil Reuter]] in March, opened properly on 26 July and finished on 15 August. I read the four chapters and cooked from the second half as I went.*
>
> ## What kind of book this is
>
> It is a textbook in a cookbook's clothes, and the illustrations are drawings and charts where you would expect photographs of finished plates. That is a decision: she does not want you matching a picture.
>
> ## What I had wrong
>
> - **I salted at the end**, like a correction. She treats salt as something done throughout and mostly at the start.
> - **I thought of acid as lemon on fish.** It is in the wine, the tomatoes, the yoghurt, the pickle on the side.
> - **I followed timings.** She says to watch the food.
>
> ## Why this is in a vault about systems
>
> Because the structure of the book is an idea I keep meeting. She fixes a very small set of things, four elements, each with a few principles, and then says **everything else is free**. The framework is tight and the cooking inside it is loose. Six laminated cards on my fridge do the same job at a smaller scale: the weeknight decision is made once, so that on a Tuesday at 17:15 the only thing I am thinking about is whether it needs lemon.
>
> That is [[💎 Standardising the boring part is what frees the interesting part]]. It has two parents, and the other is a steel box: [[📖 Levinson on the container]]. Fix the dull dimensions and the interesting variety becomes possible.
>
> ## Where I part company
>
> 1. **Four is a teaching device.** Sweetness, bitterness, texture and time all get folded in under one of the headings, and time especially deserves its own. She knows. A framework that admitted seven elements would not be remembered.
> 2. **She cooks with a restaurant's palate for salt.** Emil does too. I have landed a notch below both of them and have stopped apologising for it.
> 3. The promise that you will no longer need recipes is true for about a third of what I cook. I do not bake, and baking is where it would not hold.
>
> ## Emil, for the record
>
> He explains technique in one sentence and then makes me do it. His sentence on this book: *she is right, you have been seasoning food as if you were afraid of it.*
>
> ## In practice
>
> - Opened [[🔭 Salting and seasoning]] with a log of roast chickens.
> - Current focus in [[🪁 Cooking]]: salt earlier.
>
> ## Questions it left me with
>
> - How early is too early? The chicken at 24 hours is better than at 12. I have not tried 48.
> - Which acid goes with which fat? She has a chart. I want my own, for the six weeknight dishes.
> - What are the four elements of a newsletter issue? One idea, one story, one question. That is three. I suspect the fourth is the cut.
>
> ## To cook
>
> - **Done:** Roast chicken salted the night before
> - **Done:** Pasta water salted until it tastes of the sea
> - **Done:** Braised leeks finished with vinegar instead of more salt
> - *Still open:* Her slow-roasted salmon

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Salt, Fat, Acid, Heat*, Samin Nosrat, 2017, the four chapters of part one
> - Nosrat argues that : four elements govern how all food tastes and feels, and that understanding them replaces dependence on recipes
> - by stating that : salt enhances, fat carries and texturises, acid balances and heat transforms, and that a cook who tastes and adjusts each of these in turn can improvise within any cuisine
