---
AreaType:
  - Spirituality & Meaning
ContentType: Literature
tags:
  - Philosophy
  - Productivity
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
  - color: "#c026d3"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 📚
    label: SOURCE
    key: Source
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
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
  - color: "#c026d3"
    icon: 🧵
    label: SYNTHESIS
    key: Synthesis
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#c026d3"
    icon: ✨
    label: KEY IDEAS
    key: Top_Highlights
    type: sylvics_highlights
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 🕸️
    label: CONNECTIONS
    key: ""
    type: neural_network
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    notInText: true
  - color: "#c026d3"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 📝
    label: READING NOTES
    key: Literature_Notes
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#c026d3"
    icon: 🗣️
    label: IN SHORT
    key: In_Short
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Literature_Status: 🟢 Processed
Synthesis: |-
  In his twenties [[🏛️ Benjamin Franklin]] decided to become morally perfect, and went about it like a printer. He drew up **thirteen virtues**, each with a one-line rule: temperance, silence, order, resolution, frugality, industry, sincerity, justice, moderation, cleanliness, tranquillity, chastity, humility. He reasoned that attacking all of them at once would fail, so he took **one a week**, in an order where each would make the next easier, and went round the full list four times a year.

  The instrument was a little book. One page per virtue, ruled into seven columns for the days and thirteen rows. Each evening he put a black mark against any fault. The aim for the week was a clean line for that week's virtue, with the others left to their ordinary chance.

  What makes the passage worth keeping is the report afterwards. He found himself **much fuller of faults than he had imagined**. Order beat him entirely. Humility was added late, after a friend told him he was thought proud, and he says he never got the reality of it, only a fair appearance. And he says he never arrived at perfection, but was a better and happier man for the attempt than he would have been without it.
Permanent_Links:
  - "[[💎 A scorecard helps until it becomes the goal]]"
Top_Highlights:
  - highlight: "\"I conceiv'd the bold and arduous project of arriving at moral perfection.\""
    notes: His spelling. Public domain. I keep it as a quote note because of how straight he says something so absurd.
  - highlight: One virtue gets a week of strict attention while the rest are left to ordinary habit.
    notes: Focus by rotation. The design idea I borrowed.
  - highlight: He marks faults and leaves successes blank, so a good week is an empty row.
    notes: A chart of absences. Worth noticing what that does to the mood of the person filling it in.
  - highlight: Order defeated him, and he tells a story about a man who decides he prefers his axe speckled.
    notes: Rationalising a half-finished job. He tells it against himself.
  - highlight: He never reached the goal and judged the attempt worth it anyway.
    notes: The line that saves the whole scheme from being insufferable.
Source:
  - "[[📕 The Autobiography of Benjamin Franklin]]"
syl-icon: 📓
Dashboard_Prefix: LITERATURE NOTE
created: 2025-06-22
updated: 2025-06-29
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Public domain. One sentence quoted, in his spelling. The rest is paraphrase. I started the book on 26 May, after Lisbon, and stopped halfway on 21 June. This is the part I kept.*
>
> ## An abandoned book, honestly
>
> The first half is lively and the middle is a long list of civic projects and people I could not keep straight. I gave it four weeks and let it go. **A source can be worth one chapter.** This is the chapter.
>
> ## What is clever about the scheme
>
> - **He limits attention.** Thirteen goals, one in focus.
> - **He orders them.** Temperance first because a clear head helps everything after it.
> - **The record is daily and takes a minute.**
> - **He expects to fail.** The book has a page per virtue because he assumes there will be marks.
>
> ## What is wrong with it
>
> 1. **The marks become the object.** By his own telling he wore holes in the paper scraping old marks out, then moved to ivory leaves he could wipe. That is a man maintaining a scorecard.
> 2. **Humility on a checklist** is a joke he half sees. He says that if he had overcome his pride he would probably have been proud of his humility.
> 3. The list is one man's. *Silence* and *frugality* are a tradesman's virtues. Kindness is not on it.
> 4. Thirteen is too many. Nobody attends to the other twelve *by chance*.
>
> ## What I did with it
>
> Ran [[🧪 Franklin's chart for one value a week]] for three weeks in June, using my own values in place of his virtues. Abandoned, and the experiment note says why. I will not repeat it here, except that Franklin's ivory leaves stopped seeming funny.
>
> The wider claim is [[💎 A scorecard helps until it becomes the goal]], still a seed. The habit tracker in the daily note is the same instrument and I keep it, so I do not get to be smug. The difference I am testing is that mine records what happened and his graded what he was.
>
> Quote note: [[💬 I conceiv'd the bold and arduous project]]. See also [[📖 James on habit]], who is kinder about lapses, and [[📖 Lally on how long a habit takes]], who would tell Franklin that a week is nowhere near enough.
>
> ## Questions it left me with
>
> - When does a record start to change the thing it records? Sooner than I assumed.
> - Would the chart have worked with **three** values and not eight?
> - What will carrier scores do to carriers, once carriers can see them? Same question, bigger room.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *The Autobiography of Benjamin Franklin*, the section on his plan for moral perfection
> - Franklin argues that : character can be improved by method, one fault at a time, with a daily written record
> - by stating that : he listed thirteen virtues, gave each a week of attention in turn, marked every lapse in a small ruled book, and though he never became perfect he judged himself better for trying
