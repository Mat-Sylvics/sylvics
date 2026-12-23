---
ContentType: Literature
tags:
  - Science
  - Society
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
  *Paraphrase, not quotation: chapters 4 and 5 of [[📕 Thinking in Systems]].*

  Chapter 4 is a list of reasons our mental models fail: we watch **events** and not the behaviour over time, we think in straight lines, we draw boundaries where it is convenient, and we forget delays. The one that stayed is **bounded rationality**. Each person in a system acts sensibly on the little they can see, and the sum of sensible acts can be a result nobody wanted.

  Chapter 5 turns that into a catalogue of traps. **Policy resistance**: several actors each pull a stock toward their own goal, so every push is cancelled. **Drift to low performance**: the standard is set by recent results, so each bad month quietly lowers the bar.

  Her claim, and now mine: put different people in the same seats and you get the same behaviour. Change the information or the goal and the same people behave differently.
Permanent_Links:
  - "[[💎 The structure of a system explains more than the people in it]]"
Top_Highlights:
  - highlight: People act reasonably on the partial information in front of them; the trouble is what the information leaves out.
    notes: Chapter 4. It is the kindest explanation of a bad decision I know, and usually the correct one.
  - highlight: A system boundary is a choice made for the question in hand, not a fact about the world.
    notes: My team's boundary stops at the handover to QA. The customer's does not.
  - highlight: In policy resistance each side works harder and the stock stays where it was.
    notes: Sales pulls the date in, engineering pulls scope out, and the launch does not move.
  - highlight: When the standard follows performance down, the fix is to anchor it to the best results and not the latest ones.
    notes: Chapter 5. Our definition of a 'gentle' load test has been drifting for a year.
  - highlight: The way out of a trap is usually to change the goal or the information, not to push harder inside it.
    notes: This is where the leverage essay starts.
Source:
  - "[[📕 Thinking in Systems]]"
syl-icon: 🪤
Dashboard_Prefix: LITERATURE NOTE
created: 2025-01-19
updated: 2025-03-19
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Why I read this half against my own team
>
> The first note was about bathtubs. This one is about why clever people standing around a bathtub still get it wrong, and I read it with the launch plan open in the other window.
>
> ## Chapter 4: six ways to be surprised
>
> - **Events.** We explain the week by what happened in it. She wants the graph over months, and then the structure that draws the graph.
> - **Straight lines.** Twice the load is not twice the trouble.
> - **Boundaries.** Every diagram ends somewhere, and the thing that bites you is just past the edge.
> - **Limits.** There is always a limiting factor, and removing one promotes the next.
> - **Delays.** Covered in [[🧩 Delays in feedback]].
> - **Bounded rationality.** Nobody sees the whole. Everybody optimises their corner.
>
> ## Chapter 5: the traps I can name people in (and should not)
>
> **Policy resistance.** Joachim wants the date. Lucía wants a stable sprint. Nadia wants a test that means something. I want all three and say so in three different meetings. Each of us is rational. The launch date has not moved in six weeks and neither has the risk.
>
> **Drift to low performance.** Tomorrow I am due to agree load test volumes with Nadia. She thinks the plan is too gentle. The volumes on the table are based on what passed last time, which is this trap exactly: the bar is last quarter's result.
>
> > [!note] Where I push back
> > *Blame the structure* can become a way of never saying a hard thing to a person. Meadows does not claim people never fail. She claims structure explains **more**. I am keeping the word *more* in the title of the permanent note on purpose, and the counter-argument lives in [[🧠 Most problems are structure, not people]].
>
> ## What it produced
>
> [[💎 The structure of a system explains more than the people in it]], written the same morning, before brunch.
>
> *Added 19 March:* the retro today was blameless and it was not kindness. With the names taken out, the timeline showed two information gaps that any team would have fallen into.
>
> ## Questions it left me with
>
> - How would I *know* it was a person and not the structure? I do not have a test, only a preference.
> - If the load test standard has drifted, **who owns the anchor**? Nadia, me, or nobody, which is the usual answer.
> - She says redesign the information. What is the smallest piece of information my team is missing that Kestrel's dispatchers already have?
>
> ## Reading record
>
> - **Section read:** Chapters 4 and 5

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Thinking in Systems*, chapters 4 and 5
> - Meadows argues that : systems surprise us because each actor decides sensibly on partial information, and a small number of recurring structures turn those decisions into bad outcomes
> - by stating that : policy resistance, drifting standards and the other traps reappear with any cast of people, and loosen only when goals or information flows are redesigned
