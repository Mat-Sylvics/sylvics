---
AreaType:
  - Spirituality & Meaning
ContentType: Literature
tags:
  - Philosophy
  - Productivity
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
Literature_Status: 🟢 Processed
Synthesis: |-
  The title is the arithmetic: a life of eighty years is about four thousand weeks. Burkeman's claim is that nearly all advice about time is a way of **not looking at that number**. It promises that with the right method you will get on top of things, and then live. He says the day of being on top of things does not come, for anyone, and the methods make it worse. Clear your messages faster and you receive more messages. Become known as someone who gets things done and you are given more to do. He calls this the efficiency trap.

  So the task changes. It stops being *how do I fit it all in* and becomes **what will I neglect, on purpose**. He is concrete about it: decide in advance what to fail at, keep the list of things in progress very short, do the thing that matters first and let the rest queue, and resist the pull of the middling priorities, which are more dangerous than the trivial ones because they are good enough to justify.

  The second half is gentler. Rest that is only recovery for more work is still work. He defends hobbies, patience, and time shared with others at the cost of control over it.
Permanent_Links:
  - "[[💎 Rest is part of the programme and not a reward for it]]"
  - "[[💎 There will always be more to do than a life can hold]]"
Top_Highlights:
  - highlight: The decks never clear. Waiting until they do means waiting for ever.
    notes: The line that landed in the second flat week. It is a fact about the supply of tasks, and no verdict on me.
  - highlight: Getting more efficient increases the amount that arrives.
    notes: A backlog is a stock with an inflow that responds to the outflow. I should have seen that myself.
  - highlight: Choose what to do badly or not at all, and choose it beforehand.
    notes: He calls it strategic underachievement. I skipped an issue four days before reading this.
  - highlight: The dangerous items are the fairly important ones.
    notes: They eat the hours meant for the one or two that matter.
  - highlight: Leisure used as an investment in future output is not leisure.
    notes: Uncomfortable. See the value I added in March.
  - highlight: Seen from far enough away, nothing I do will matter much, and that is a relief.
    notes: His cure for the weight of having to use a life well.
Source:
  - "[[📕 Four Thousand Weeks]]"
syl-icon: ⏳
Dashboard_Prefix: LITERATURE NOTE
created: 2025-07-20
updated: 2025-07-27
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. Read 9 to 19 July: the heat wave, 34 degrees in the flat, Jonas at the studio until ten.*
>
> ## State of the reader
>
> This goes in the note because it changed the reading. I was in the middle of what I later called [[🕯️ The flat weeks]]. Nothing wrong, nothing right. I had decided on the 16th to skip the 17 July issue and felt it as a failure of throughput.
>
> ## What the book did with that
>
> It took away the frame. **There was never going to be a version of July in which everything was done.** The skipped issue was a choice about what to neglect, made late and without grace, but a choice. That is [[💎 There will always be more to do than a life can hold]].
>
> ## The useful parts, as rules I can test
>
> - **Pay time first.** Put the hour for the thing that matters at the front of the day. My 300 words already work like this. Work projects do not.
> - **Three things in progress, no more.** A fourth waits until one is finished.
> - **A fixed list of things I am currently bad at.** On purpose.
> - **Rest that is for nothing.** Bram's deload week taught me the body's version in March: [[💎 Rest is part of the programme and not a reward for it]].
>
> ## Argument
>
> 1. He is hard on productivity systems, and I am writing this inside one. My defence: this vault is finished, and I am not allowed to improve it. A system only becomes his trap when tending it replaces the work, which is my own history four times over.
> 2. *Embrace your limits* is easier from a writer's desk than in a job with a customer renewal wobbling. He knows this and says it once, briefly.
> 3. The cosmic view comforts me for about a day. Then the roadmap is still due.
> 4. He leans on Heidegger for a chapter and I skimmed it.
>
> ## Alongside
>
> - [[📖 Seneca on the shortness of life]], read the weekend before. Seneca says life is long if you stop giving it away. Burkeman says it is short whatever you do, so choose. I think Burkeman is the more honest and Seneca the better company.
> - Opened the contemplation [[🏔️ On being more than a job]].
>
> ## Questions it left me with
>
> - What is on my *deliberately bad at* list for the autumn? I can name what I would like to drop. I have not dropped it.
> - If the newsletter went to monthly, would I write better or just less?
> - Is the sabbatical a way of clearing the decks before living? That would be the exact mistake he describes.
>
> ## Reading record
>
> - **Finished:** 19 July 2025

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Four Thousand Weeks: Time Management for Mortals*, Oliver Burkeman, 2021
> - Burkeman argues that : a finite life cannot hold everything worth doing, and that accepting this is the start of using time well
> - by stating that : efficiency only increases the inflow of demands, so the real skill is deciding in advance what to neglect, keeping few things in progress, and allowing rest that serves nothing
