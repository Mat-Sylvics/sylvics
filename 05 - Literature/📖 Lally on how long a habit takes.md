---
AreaType:
  - Personal Growth
ContentType: Literature
tags:
  - Psychology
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
  *Paraphrase, not quotation: the full paper, [[🔬 How are habits formed - Modelling habit formation in the real world]].*

  Ninety-six volunteers each chose one small daily behaviour to do in a fixed situation, such as a glass of water with breakfast or a walk before dinner, and reported for twelve weeks whether they had done it and **how automatic it felt**. The researchers fitted a curve to each person's automaticity scores: steep gains early, then a plateau.

  For the people whose data the curve described well, the time to reach 95 percent of their own plateau had a **median of 66 days and a range from 18 to 254**. Harder behaviours, exercise for one, took longer than drinking water. And **one missed opportunity did not measurably lower the curve**.

  So the popular number is real, and it is the least interesting thing in the paper. The finding is the spread: a factor of fourteen between the quickest person and the slowest.
Permanent_Links:
  - "[[💎 One missed day does not break a habit]]"
  - "[[💎 A habit takes months and not three weeks]]"
Top_Highlights:
  - highlight: Automaticity rises quickly at first and then levels off; the curve is an asymptote, not a straight line.
    notes: The early repetitions are worth the most. Good news for week one, bad news for week six, when nothing seems to be happening.
  - highlight: Median 66 days, range 18 to 254.
    notes: The median is quoted everywhere. The range is the result. See the fact note.
  - highlight: "The upper end of the range is an extrapolation: the study ran for 84 days, so 254 comes from extending a fitted curve."
    notes: Worth saying out loud whenever the number is used. Mine included.
  - highlight: Missing a single day made no material difference to habit formation.
    notes: This is the sentence I wanted after reading James. A data point, not a permission slip.
  - highlight: More complex behaviours took longer to become automatic than simple ones.
    notes: A glass of water is not a strength session. Obvious, and absent from every poster.
Source:
  - "[[🔬 How are habits formed - Modelling habit formation in the real world]]"
syl-icon: 📈
Dashboard_Prefix: LITERATURE NOTE
created: 2025-03-02
updated: 2025-05-04
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## What they did
>
> - **Who:** 96 volunteers, mostly students, recruited at a London university.
> - **What:** each picked an eating, drinking or activity behaviour and tied it to a daily cue of their choosing.
> - **Measure:** a daily self-report of whether they did it, and a short questionnaire on automaticity (does it happen without thinking, is it hard not to do).
> - **Analysis:** an asymptotic curve fitted per person. Of the 96, 82 gave enough data, and the curve was a good fit for only 39 of them. The headline figures come from those 39.
>
> ## What they found, in the order I care about
>
> 1. **The spread is enormous.** 18 days to 254.
> 2. **A miss is noise.** One skipped opportunity did not dent the curve.
> 3. **Consistency early matters most**, because that is where the curve is steepest.
> 4. **The plateau differs by person.** Some people's ceiling of automaticity was simply lower.
>
> ## How much weight it will bear
>
> > [!note] Less than its fame suggests
> > Thirty-nine people. Self-reported feelings of automaticity. Behaviours the participants chose themselves, so nobody was trying to form a habit they disliked. Twelve weeks. Hale would call this a pilot. I am treating it as the best available estimate and not as a law, which is more than most uses of the number do.
>
> Also: the paper measures one **missed day**. It says nothing about a week and a half in a row, which is what I actually did in February. I cannot claim it for that.
>
> ## Against James
>
> [[📖 James on habit]] says never allow an exception. This says the first exception costs almost nothing. They can both be right if James is describing what a lapse does to **resolve** and Lally what it does to **automaticity**. My rule is in between: one miss is noise, two are a decision.
>
> ## What I changed
>
> - Planning horizon for any new habit: about ten weeks, with a shrug.
> - Each habit gets a [[🧩 Minimum viable habit]] so that a bad day still counts as an opportunity taken.
> - The fact itself is filed at [[💡 The median time to form a habit in one study was 66 days]].
>
> ## What it produced
>
> [[💎 One missed day does not break a habit]] and [[💎 A habit takes months and not three weeks]], both this morning.
>
> ## Related notes
>
> - [[💡 The median time to form a habit in one study was 66 days]]
> - [[🧩 Minimum viable habit]]
> - [[📖 James on habit]]
>
> ## Reading record
>
> - **Weight of the evidence:** suggestive

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *How are habits formed: Modelling habit formation in the real world* (2010), the whole paper
> - Lally and colleagues argue that : habit strength grows along a curve that flattens, and the time it takes varies widely between people and behaviours
> - by stating that : in their sample the median time to near-maximum automaticity was 66 days with a range of 18 to 254, and that a single missed day did not materially change the trajectory
