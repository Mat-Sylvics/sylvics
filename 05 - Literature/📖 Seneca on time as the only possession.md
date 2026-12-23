---
AreaType:
  - Spirituality & Meaning
ContentType: Literature
tags:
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
  The first of the letters is a page and a half and I have now read it more often than anything else in the vault. [[🏛️ Seneca]] tells Lucilius to **claim himself for himself**, and to gather up the time that until now has been taken from him, or stolen, or has simply slipped away. Those are three different losses and he means the distinction: some hours are seized by others, some are filched without our noticing, and some we let fall.

  Then the accounting. Most of life, he says, goes in doing badly, a good part in doing nothing, and the whole of it in doing something other than what we meant. We are wrong to think of death as ahead of us. Much of it is already behind: the years gone are in its hands.

  The centre is one sentence: everything else we hold belongs to someone else, and **time alone is ours**. And yet it is the one thing people will give to anyone who asks, and the one loan nobody thinks they owe for.

  He does not pretend to be better. He says he cannot claim to waste nothing, only that he can say what he wastes and why.
Permanent_Links:
  - "[[💎 Time is the only thing I own that cannot be earned back]]"
Top_Highlights:
  - highlight: "\"Nothing, Lucilius, is ours, except time.\""
    notes: Gummere's translation, public domain, checked against the text. The axiom came from this line.
  - highlight: "\"While we are postponing, life speeds by.\""
    notes: Also Gummere, also checked. Kept as a quote note and it comes up as a daily quote often enough to annoy me.
  - highlight: Time is taken by force, or stolen, or it slips away, and the last is the most shameful.
    notes: Three losses. Most of mine are the third kind.
  - highlight: Hold today firmly and you will depend less on tomorrow.
    notes: Not a call to hurry. A call to stop deferring.
  - highlight: "He keeps an account: he cannot say he loses nothing, but he knows what, and why, and how."
    notes: A ledger without a judge. This is the tone I want for my own reviews.
  - highlight: "Thrift that begins at the bottom of the cask comes too late: what is left is little and it is the dregs."
    notes: The reason to start in February and not at sixty.
Source:
  - "[[📕 Moral Letters to Lucilius]]"
syl-icon: 🕰️
Dashboard_Prefix: LITERATURE NOTE
created: 2025-02-01
updated: 2025-07-13
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Letter 1, in Richard Gummere's Loeb translation, which is in the public domain. The two lines in quotation marks above are his wording, checked. Everything else is mine.*
>
> ## How it got here
>
> I began the *Letters* on Sunday 26 January as an experiment: **one letter on a Sunday morning**, after the walk, before the money check. This was the first, and I wrote the note the following Saturday.
>
> ## What it says, plainly
>
> - You own very little. Your time is the exception.
> - You are careless with exactly that.
> - Being careless with it is so normal that nobody counts it as a debt when they take it from you.
> - The fix is modest: **know where it goes**.
>
> ## Why this one stuck
>
> Because of the ending. He does not finish on a command. He finishes by admitting he is in the same position as his reader, slightly better only in that he keeps the books. That is an attitude I can use. A Sunday review in that spirit has no moral in it, only entries.
>
> It became [[⚓ Time is the only thing I own]] the same day, and later [[💎 Time is the only thing I own that cannot be earned back]], which adds the comparison with money that he leaves implicit: a euro spent can be earned again and an evening cannot.
>
> ## Where I argue
>
> 1. **He overstates ownership.** My time from nine to six is under contract, and I signed it. What I own is narrower: the mornings before the tram, the evenings, the weekends. [[📖 Bennett on the evening hours]] is more accurate about this than Seneca is.
> 2. **It is a letter from a very rich man to a comfortable one.** The advice assumes the time is there to be reclaimed.
> 3. Taken too hard, it turns every pleasant idle hour into a loss on a ledger. I do not think he means that, but the text allows it.
>
> > [!note] Updated 13 July
> > Read the long essay this weekend: [[📖 Seneca on the shortness of life]]. Same argument at twenty times the length and half the charm. This letter is the one to keep. The quote note is [[💬 While we are postponing, life speeds]].
>
> ## Goes with
>
> - [[⚓ Time is the only thing I own]]
> - [[💬 While we are postponing, life speeds]]
> - [[🏛️ Seneca]]
> - [[⚓ Audit the day without a judge]]

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Moral Letters to Lucilius*, letter 1, Gummere's translation
> - Seneca argues that : time is the only thing a person truly owns, and the thing they guard least
> - by stating that : hours are taken, stolen or let slip without being counted as a loss, that postponement lets life run past, and that the remedy is to keep an honest account of where each day goes
