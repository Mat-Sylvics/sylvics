---
AreaType:
  - Personal Growth
ContentType: Literature
tags:
  - Psychology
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
  *Public domain (1890), so the highlights are quoted exactly. The rest is my summary of [[📕 The Principles of Psychology, chapter IV - Habit]].*

  James begins with matter and ends with morals. Living tissue is **plastic**: it yields to use and keeps the shape. A path once taken through the nervous system is easier to take again, so repeated acts need less and less attention until they run without it. That is a gift. Whatever is handed to habit stops costing thought, and the mind is free for the work that needs it.

  The practical half gives maxims for acquiring a habit, two of them borrowed from Alexander Bain: start with as much force and public commitment as you can; **allow no exception** until the habit is rooted; act at the first opportunity on every resolution; and keep the capacity for effort in training by doing some small hard thing daily.

  I accept three of the four. The second I think is wrong, and I can say why.
Permanent_Links:
  - "[[💎 A habit needs a fixed cue more than it needs motivation]]"
Top_Highlights:
  - highlight: “Habit is thus the enormous fly-wheel of society, its most precious conservative agent.”
    notes: The famous line, kept as a quote note. A flywheel stores effort and gives it back smoothly. It also resists every change of speed, including the ones you want.
  - highlight: “The great thing, then, in all education, is to make our nervous system our ally instead of our enemy.”
    notes: The best single sentence on habit I know. The point is not discipline. The point is to stop needing it.
  - highlight: “There is no more miserable human being than one in whom nothing is habitual but indecision.”
    notes: Me, in the week of 10 February, deciding each morning whether to walk.
  - highlight: “Never suffer an exception to occur till the new habit is securely rooted in your life.”
    notes: The second maxim. This is the one I argue with below.
  - highlight: “Keep the faculty of effort alive in you by a little gratuitous exercise every day.”
    notes: The last maxim. He compares it to paying insurance on a house. Monday squats, more or less.
Source:
  - "[[📕 The Principles of Psychology, chapter IV - Habit]]"
syl-icon: 🎡
Dashboard_Prefix: LITERATURE NOTE
created: 2025-02-26
updated: 2025-03-24
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Why this chapter, this week
>
> I read it twice in the days after the slip. Every habit I had built in January fell over between the 10th and the 20th: no walks, no writing, takeaway. I wanted to know whether that meant they were never habits.
>
> ## The physiology (1890 edition)
>
> His mechanism is currents wearing channels in the brain. The detail is of its time. The shape of it has held: repetition lowers the cost of an act and shifts it out of attention. He lists what follows from that.
>
> - Habit **simplifies** movements and makes them accurate.
> - Habit **reduces fatigue**.
> - Habit **frees attention**: each step cues the next without a decision in between.
>
> That third point is the one I built on. In a habitual chain, the *end of one act is the trigger for the next*. Nothing in his account requires feeling like it.
>
> ## The maxims
>
> 1. Launch with a strong and decided initiative. Tell people. Arrange your circumstances.
> 2. No exceptions until it is rooted. He compares a lapse to dropping a ball of string you have been winding: one slip undoes many turns.
> 3. Seize the first chance to act on a resolution. A fine feeling that is not acted on does harm.
> 4. A little voluntary effort every day, for its own sake.
>
> ## Where I disagree with the second maxim
>
> > [!note] The ball of string
> > It is a vivid image and I think it describes **shame**, not habit. In February I missed more than a week running. What I notice is that the first miss cost nothing and the *story I told about it* cost all the others. A rule of *never* turns one miss into proof that the whole thing was a fiction. I would rather have a rule that survives contact with a bad week.
>
> He has a second problem, which is class. By thirty, he says, character has set like plaster. He means it as a warning to the young. Read at thirty-three it is merely rude, and I do not think it is true: I did my first pull-up at thirty-two.
>
> ## What I am doing with it
>
> [[🧪 Walk first, write second]] began on Monday. It is his third point made into a test: the walk is the cue, the writing follows, and motivation is not consulted.
>
> More on the man in [[🏛️ William James]]. The quote is at [[💬 Habit is thus the enormous fly-wheel]].
>
> ## What it produced
>
> [[💎 A habit needs a fixed cue more than it needs motivation]], today, on the tram home.
>
> *Added 24 March:* the experiment has ended and the walk predicted the writing better than sleep did. The data on missed days is in [[📖 Lally on how long a habit takes]], and it sides with me.
>
> ## Reading record
>
> - **Times read:** twice
> - **Read on:** 25 February 2025

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *The Principles of Psychology*, chapter IV, *Habit*
> - James argues that : habit is the nervous system keeping the shape of what it repeatedly does, and that a good life depends on handing as much as possible to it early and deliberately
> - by stating that : repetition makes action cheap and automatic, each act in a chain cues the next, and new habits are secured by a strong start, no exceptions, immediate action and daily voluntary effort
