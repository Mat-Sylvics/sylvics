---
AreaType:
  - Spirituality & Meaning
ContentType: Literature
tags:
  - Philosophy
  - Psychology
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
Literature_Status: 🟡 Processing
Synthesis: |-
  This note collects passages I marked between May and August, all on one theme. [[🏛️ Marcus Aurelius]] never states the division of things into what is ours and what is not as a doctrine. That is Epictetus, whom he read. He **applies** it, over and over, to whatever went wrong that day.

  Three moves recur. First, **the trouble is in the judgement**. If something outside distresses you, he says, what hurts is your estimate of it, and you can withdraw that. Take away the opinion that you were harmed and the harm goes with it. Second, **the inner retreat**. People want houses in the country or by the sea. He says the quietest place is always available: go into your own mind, briefly, and come back. Third, and the one I use most, **the obstacle converted**. Other people can block an action, but they cannot block the intention or the disposition behind it, because the mind adapts and turns the hindrance into material. What stood in the way of the act becomes the next act.

  Read together they describe a narrow territory, my judgement and my response, and a very large one that is none of my business.
Permanent_Links:
  - "[[💎 I can listen to a system but I cannot control it]]"
  - "[[💎 The obstacle in front of the work is part of the work]]"
Top_Highlights:
  - highlight: If something external pains you, the pain comes from your judgement of it, and that can be revoked now.
    notes: Book 8.47. True more often than I like, and not always.
  - highlight: Remove the thought that you have been wronged and the sense of injury goes too.
    notes: Book 4.7. Useful at about 60 per cent strength.
  - highlight: The mind turns whatever blocks its activity into a means of continuing it.
    notes: Book 5.20. The source of the obstacle axiom. Paraphrased, although Long is free to quote.
  - highlight: Nowhere is quieter than your own mind, so retreat there often and briefly.
    notes: Book 4.3. A retreat with a return ticket. He does not mean to stay.
  - highlight: "People exist for one another: teach them, or bear with them."
    notes: Book 8.59. The corrective. Control of the self does not mean leaving everyone else to it.
Source:
  - "[[📕 Meditations]]"
syl-icon: ⚖️
Dashboard_Prefix: LITERATURE NOTE
created: 2025-08-17
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Long's translation is in the public domain, but I have paraphrased everything here: these are passages gathered over a summer and I did not check each one word for word.*
>
> ## Three times this year
>
> The passages were marked for reasons.
>
> 1. **The launch.** At 23:40 on 11 March duplicates began appearing, and at 02:40 we rolled auto-triage back. What was mine: the call, and how I spoke to people at that hour. What was not: the bug, already written.
> 2. **The finger.** A pulley strain on 15 March. Six weeks without crimping, months of slabs. Mine: turning up, the loading pin, my feet.
> 3. **The reorganisation.** Announced 29 April. Dov gone by the end of June. Nothing in it was mine except how I ran the merged team's first quarter.
>
> Each fits the sentence [[💎 I can listen to a system but I cannot control it]], which I had first from [[📖 Meadows on dancing with systems]]. Marcus supplies the personal half: what to do with yourself while the system does what it does.
>
> ## The obstacle
>
> [[💎 The obstacle in front of the work is part of the work]] comes from book 5. The finger is my example. I could not pull on small holds, so I climbed slabs, and slabs are footwork, and my footwork had been the weak part for three years. The obstacle did not get out of the way. It **was** the training. The axiom is [[⚓ The obstacle is part of the work]].
>
> ## My caveats, which I want on the record
>
> - **The line is not as clean as he draws it.** Between *mine* and *not mine* there is a wide band of things I can influence without controlling: a colleague's decision, a customer's renewal, whether I am put forward. Stoicism read lazily files all of that under *not mine*, and that is how you end up never asking for anything.
> - **Some pain is not a judgement.** A strained tendon hurts whatever opinion I hold.
> - **He was an emperor.** Rather more was in his control than in most people's, and he still wrote this every night. I find that reassuring and also a little funny.
>
> So the axiom I wrote today, [[⚓ Sort what is mine from what is not]], has a third pile: *mine to try*.
>
> > [!note] Added 16 November
> > Two days after *not this cycle*. The decision was not mine. The case was, and the asking was. The third pile held.
>
> ## Reading record
>
> - **Passages:** Books 4.3, 4.7, 5.20, 8.47, 8.59

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Meditations*, books 4, 5 and 8, Long's translation
> - Marcus Aurelius argues that : only my judgements and responses are mine, and that disturbance and obstruction can both be handled from there
> - by stating that : distress comes from an opinion that can be withdrawn, the mind has its own retreat, and anything that blocks an action can be taken up as the material for the next one
