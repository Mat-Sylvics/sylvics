---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Productivity
  - Business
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
  *Paraphrase, not quotation: the whole essay, [[📰 Maker's Schedule, Manager's Schedule]].*

  Graham says there are two ways of using a day. A **manager's** day is cut into hours, and the default is to change task at each one. A meeting costs a slot. A **maker's** day, for someone who writes or programmes, runs in units of **half a day at least**, because it takes that long to load a hard problem into your head and do something with it.

  When the two meet, the maker loses. **One meeting can cost a whole afternoon**: it splits the time into two pieces, each too small for real work, and the knowledge that it is coming spoils the hours before it. To a manager the meeting looked free.

  Most powerful people are on the manager's schedule and do not see the cost they impose. His own fix was to push meetings to the end of the working day, in a block.

  I am on both schedules in the same week.
Permanent_Links:
  - "[[💎 The first hour of the day decides who owns the rest]]"
  - "[[💎 Makers need half days and managers need hours]]"
Top_Highlights:
  - highlight: The manager's unit is the hour; the maker's is the half day.
    notes: The whole essay in nine words. It is why a calendar that looks half empty can be full.
  - highlight: A single meeting in an afternoon breaks it into two parts that are each too short to start anything hard.
    notes: Tuesday, 14:00, forty minutes. Nothing written that day.
  - highlight: "An upcoming meeting changes the hours before it: you avoid starting what you cannot finish."
    notes: The part people do not believe until you say it. I do not open the draft at 10:00 if there is a call at 11:00.
  - highlight: People on the manager's schedule can arrange a meeting at no cost to themselves and assume the same is true of the other person.
    notes: I am this person to Oskar, Felix and Mikkel three days a week.
  - highlight: Cluster the interruptions at the edge of the day so that the middle stays whole.
    notes: His office hours. My version is two mornings.
Source:
  - "[[📰 Maker's Schedule, Manager's Schedule]]"
syl-icon: ⏳
Dashboard_Prefix: LITERATURE NOTE
created: 2025-01-18
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The January re-read
>
> Third January running. It takes six minutes and I get something different each time. In 2023 I read it as a maker with a grievance. This year I read it as the manager in the story.
>
> ## The argument
>
> 1. Two kinds of schedule exist and each is reasonable for its own work.
> 2. They collide, and the collision is **asymmetric**: an hour's meeting costs the manager an hour and the maker a half day.
> 3. The cost is invisible to the person causing it.
> 4. So the maker has to defend blocks of time, and the manager has to learn to see them.
>
> The concept is filed as [[🧩 Maker and manager time]].
>
> ## My week, honestly
>
> | | Schedule | Why |
> |---|---|---|
> | Monday | Maker, in theory | Home. Spec writing, newsletter thinking |
> | Tuesday to Thursday | Manager | Office. Stand-up, one-to-ones, customers |
> | Friday | Maker, in theory | Home. The thing I put off all week |
>
> *In theory*, because last year people booked my Monday and Friday mornings and I let them, on the grounds that the calendar showed them free. I counted yesterday: of the last ten Monday mornings, seven had a meeting in them before noon.
>
> ## Where I argue with him
>
> > [!note] He writes from the comfortable side
> > Graham could move his meetings to the end of the day because founders wanted his money and came when he said. Most makers cannot set terms like that. The essay ends by asking managers for understanding, which is a polite way of admitting the maker has no leverage.
> >
> > And he treats the two as different **people**. I am both, on different days, and the harder problem is internal: on a manager day my head is in hourly pieces, and it does not reassemble by 08:00 on Friday because the calendar says so.
>
> He also takes for granted that the maker's work is the valuable work. Some of the most useful things I do are twenty-minute conversations that save Felix a day. A day of those is not a failed maker day.
>
> ## What I did about it
>
> - [[📜 No meetings on Monday and Friday mornings]]: blocked in the calendar from Monday the 20th. Not *focus time*, which people book over. An appointment, with a name.
> - On office days I stop pretending. Meetings are stacked so that the engineers get whole afternoons, even if I do not.
> - The morning itself is protected before the calendar starts: walk, then 300 words, then the inbox.
>
> ## What it produced
>
> - [[💎 Makers need half days and managers need hours]]
> - [[💎 The first hour of the day decides who owns the rest]] (begun here; it took Marcus Aurelius to finish it)
>
> Both written at Lantern Coffee before climbing, in what Graham would recognise as a single uninterrupted block.
>
> *Added 21 December:* the mornings held about 70 percent of the time over the year. Every one of the rest was a meeting I accepted myself.
>
> ## Reading record
>
> - **Times read:** three times
> - **Favourite:** yes, one of the few I would hand to someone else

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Maker's Schedule, Manager's Schedule* (2009), the whole essay
> - Graham argues that : people who make things need time in half-day units, people who manage work in hours, and a meeting that is cheap for the second is expensive for the first
> - by stating that : a meeting splits a maker's half day into unusable pieces and shadows the hours before it, and that those who schedule in hours cannot see this cost unless they are told
