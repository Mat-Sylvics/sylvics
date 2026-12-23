---
AreaType:
  - Spirituality & Meaning
ContentType: Literature
tags:
  - Philosophy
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
  The essay is a letter to a man named Paulinus, who ran the grain supply of Rome, and its opening is the thesis: we are not given a short life, **we make it short**. There is enough of it for the largest undertakings if it is all invested. It feels brief because most of it is handed to other people and other aims, and we only notice at the end.

  [[🏛️ Seneca]]'s evidence is how differently we treat money and time. Nobody lets a stranger walk off with their property. Everybody lets a stranger walk off with their afternoon. He goes through the *preoccupied* one by one: the advocate living on applause, the man worn out by attending on the powerful, the collector, the one planning a retirement he keeps postponing. Their common fault is that they live in the future. They arrange life and do not get round to it.

  Against them he sets the person who keeps time for themselves and spends it on philosophy, in the company of the dead thinkers, who are always in and never send you away poorer. He closes by telling Paulinus to leave the grain accounts and keep some of his life for himself.
Permanent_Links:
  - "[[💎 Time is the only thing I own that cannot be earned back]]"
Top_Highlights:
  - highlight: Life is long enough, if it is not squandered.
    notes: The claim of the essay. A modern translation, so my words throughout.
  - highlight: We guard property like misers and hand out time like spendthrifts.
    notes: The comparison I cannot now stop making when a meeting is added to my calendar.
  - highlight: A man may have existed for eighty years and lived for very few of them.
    notes: Being tossed about in harbour is not a voyage. His image, roughly.
  - highlight: "The greatest obstacle to living is expectation: it hangs on tomorrow and loses today."
    notes: Postponement as the real thief. The same thought is in the first letter.
  - highlight: You can adopt yourself into any household of the past and inherit what it thought.
    notes: His defence of reading. The part I agree with without reservation.
Source:
  - "[[📰 On the Shortness of Life]]"
syl-icon: ⌛
Dashboard_Prefix: LITERATURE NOTE
created: 2025-07-13
updated: 2025-07-20
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase from a modern translation. The essay itself is ancient and free to quote, the translation I read is not, so there are no quotation marks here. Read on 12 and 13 July, the hottest weekend of the year, with the balcony door open and Pallet flat on the tiles.*
>
> ## Reading it in a low week
>
> On the Sunday I wrote *flat, not sad* in the journal. This is not the obvious text for that. It is a scolding. But a scolding from two thousand years away is oddly bearable, and the diagnosis fitted: I could not have said what the previous week had been spent on.
>
> ## What I take
>
> - **Time is the one account that only goes down.** I had this from the first letter in February, as [[⚓ Time is the only thing I own]]. Here it gets its long form, and the permanent note [[💎 Time is the only thing I own that cannot be earned back]] is fed by both.
> - **Busyness is no defence.** His preoccupied people are all industrious.
> - **The audit.** He asks the reader to add up the days given to creditors, patrons, quarrels and running about town. I tried it on one week of my calendar. Sobering, though not as bad as he would predict.
>
> ## What I leave
>
> 1. **He was one of the richest men in Rome.** Advising a civil servant to retire to philosophy costs him nothing. Somebody has to count the grain. Paulinus's job fed a city, and Seneca waves it off as a waste of a good mind.
> 2. **His leisure rests on other people's time.** He does not seem to notice who is cooking.
> 3. He despises nearly every use of a life except his own. A man who arranges his books or follows the games is, to him, as lost as a drunk. I do not accept that the only unwasted hour is a studious one. Saturday at the climbing wall is not preparation for anything.
> 4. He assumes the time is yours to reclaim. For most people, then and now, a good part of it is sold.
>
> So: **the ledger yes, the contempt no.** See [[📖 Seneca on time as the only possession]] for the shorter and better version, and [[📖 Burkeman on finitude]] for the reply I read the following week.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *On the Shortness of Life*, written about AD 49, read in a modern translation
> - Seneca argues that : life is not short, we waste most of it, and what remains feels short
> - by stating that : people protect money and give away time, live in expectation of a later that does not come, and could have enough life if they kept it for themselves and for thought
