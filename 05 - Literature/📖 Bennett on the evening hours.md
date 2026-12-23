---
AreaType:
  - Recreation
  - Personal Growth
ContentType: Literature
tags:
  - Productivity
  - Literature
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
  *Public domain (1908), so the highlights are quoted exactly. Everything else is my summary of [[📕 How to Live on 24 Hours a Day]].*

  Bennett writes for the clerk who takes the 09:10 into London and feels, vaguely, that his life is happening somewhere else. His argument has two steps. First, **time is the one income that is paid equally to everyone and cannot be saved, borrowed or stolen**. Second, the ordinary worker treats the eight hours at the office as *the day* and everything around it as margin. Bennett reverses that. The sixteen hours from leaving work to returning are the real day, a day inside the day, and nobody is paying for them.

  His prescription is modest to the point of comedy: ninety minutes on three evenings a week, plus the morning train. Start small, because a grand plan that fails teaches you to stop planning.

  Bossy, dated, and right about evenings.
Permanent_Links:
  - "[[💎 Evenings are the only hours nobody is paying for]]"
Top_Highlights:
  - highlight: “You wake up in the morning, and lo! your purse is magically filled with twenty-four hours of the unmanufactured tissue of the universe of your life!”
    notes: Chapter 2. The image the whole book hangs on, and the one I kept as a quote note. It makes time a daily payment and not a possession.
  - highlight: “We have, and we have always had, all the time there is.”
    notes: Chapter 1. The end of *when I have more time*. I have said that sentence about the book for two years.
  - highlight: “You cannot waste to-morrow; it is kept for you.”
    notes: "Chapter 2. The kind half of the argument: yesterday's wasted evening does not put me in debt."
  - highlight: “Beware of undertaking too much at the start. Be content with quite a little.”
    notes: Chapter 3. This is why the writing habit has a minimum of one sentence. He is firmer about small starts than any modern habit book I have read.
Source:
  - "[[📕 How to Live on 24 Hours a Day]]"
syl-icon: 🌙
Dashboard_Prefix: LITERATURE NOTE
created: 2025-01-05
updated: 2025-03-30
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Who he is talking to
>
> A salaried man in 1908 with a season ticket and a vague dissatisfaction. Swap the train for tram line 4 and it is uncomfortably close. [[🏛️ Arnold Bennett]] was a novelist who wrote this as a string of newspaper pieces, and it has the tone of someone who has been asked the same question at too many dinners.
>
> ## The argument, in order
>
> 1. **The daily miracle.** Time arrives fresh each morning in equal amounts. See [[💬 You wake up in the morning, and lo]].
> 2. **The wish to do more.** Most people carry a low ache that they are not using their lives. He takes the ache seriously and refuses to flatter it.
> 3. **Precautions.** Do not start with a heroic programme. Expect your own nature to resist.
> 4. **The cause of the trouble.** We call the working hours *the day* and treat the rest as leftover.
> 5. **The remedy.** Treat the hours outside work as a complete day in themselves. Claim a small, fixed part of the evening, and use the commute to practise holding the mind on one subject.
> 6. **Warnings.** Do not become a prig about it. Do not let the plan own you.
>
> ## What I take
>
> **The evening is the unpaid part.** Halden buys my days. The course on Tuesdays and the newsletter both live after 18:00, and they are the two things this year I would describe as mine.
>
> **Small and fixed.** [[🔹 Write 300 words]] is set deliberately low for this reason. He would call 300 words an ambitious start.
>
> ## Where I part company
>
> > [!note] He has a housekeeper
> > The book assumes someone else cooks the dinner and washes up. His clerk comes home to a meal. Take the cooking, the laundry and the Saturday clean out of my sixteen hours and the day inside the day is rather shorter. He also thinks tiredness after work is mostly imagination. It is not, and February will no doubt prove it.
>
> He is dismissive of novels as serious evening reading, which is rich from a novelist. And his **mornings** go by in a paragraph, where mine do most of the work.
>
> ## What it produced
>
> [[💎 Evenings are the only hours nobody is paying for]], written the same Sunday as the decision not to rebuild.
>
> *Added 30 March:* three bad weeks in February and the evenings were the first thing to go. He did not warn me that an unpaid hour is also an undefended one.
>
> ## Related notes
>
> - [[🏛️ Arnold Bennett]]
> - [[💬 You wake up in the morning, and lo]]
> - [[🔹 Write 300 words]]
>
> ## Reading record
>
> - **Times read:** once

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *How to Live on 24 Hours a Day*, all twelve short chapters
> - Bennett argues that : the hours outside paid work are a whole day in their own right, and that a life is made or wasted there
> - by stating that : time is issued equally and daily and cannot be hoarded, that we wrongly treat the working day as the only day, and that a small fixed claim on the evening, begun modestly, is enough to change the rest
