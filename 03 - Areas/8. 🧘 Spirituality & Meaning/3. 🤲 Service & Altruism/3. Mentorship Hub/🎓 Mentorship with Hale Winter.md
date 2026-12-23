---
Status: Active
Subtitle_Key: Focus_Area
Role: Mentors me
Focus_Area: Statistics as a way of asking, not a way of answering
Last_Session: 2025-12-10
Next_Milestone: Decide by the end of January whether to take the applied modelling module
Outcome: "Module I: 74. Module II: 81. More useful than either number: I ask a smaller question first."
Core_Value: "[[🧭 Stay curious]]"
Person: "[[Hale Winter]]"
Background: |-
  [[Hale Winter]] teaches Statistics for Product Decisions at Vellan Open College, a fictional evening college. He is 58, a former industrial statistician, wears the same cardigan every Tuesday, and teaches with real data from a biscuit factory where he spent eleven years finding out why the biscuits were not round.

  He is my lecturer. I list him as a mentor because of what happens **after** the lecture, in the ten minutes when he packs his bag slowly on purpose.

  **How he teaches, one to one**
  You ask a question. He answers with a smaller question. You answer that. He asks a smaller one. After four of these you are standing on the answer, and he has said nothing you could quote.

  **Three conversations that moved something**
  - **The midterm.** 68, three weeks after the launch. His line on the paper was that I know more than this shows. In office hours he did not go through the paper. He asked which question I had *read* wrongly and not which I had answered wrongly. It was two of the six.
  - **The interval.** I wanted to present the triage test as a single number. He asked who would be hurt if the number was at the low end of its range. I presented the interval.
  - **December.** He suggested the applied modelling module next year, and separately asked me to give a guest session to his next class.

  Everything from both modules lives in [[📂 Statistics for Product Decisions]]. The skill he is responsible for is [[♦️ Statistics for decisions]]: 35 in January, 58 in December.
sylvics-up: "[[0. Service & Altruism Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - sylvics-dashboard
  - transparent-bg
syl-icon: 🍪
Header_Schema:
  - color: '#c084fc'
    icon: 🤝
    label: Role
    key: Role
    type: select
    options:
    - Mentors me
    - I mentor
    - Two-way
    formula: ''
    folder: ''
    hideZero: false
    subFormula: 'const st = String(p.Status || ''''); const v = p.Person; const t = String((v && v.path) || (Array.isArray(v) ? v[0] : v) || '''').replace(/^.*?\[\[|\]\].*$/g, '''').split(''|'')[0].trim(); const out = []; if (st) out.push(st); if (t) out.push(''<a data-href="'' + t.replace(/"/g, ''&quot;'') + ''" style="color: inherit; text-decoration: underline dotted; cursor: pointer;">contact note ↗</a>''); return out.join('' · '');'
    subFields:
    - key: Status
      label: Status
      type: select
      options:
      - Active
      - Paused
      - Past
    - key: Person
      label: 'Contact note, as a link: [[Name]]'
      type: text
    subTitle: Status and contact
  - color: '#e5e7eb'
    icon: 📅
    label: Last session
    key: Last_Session
    type: formula
    options: []
    formula: 'const L = Array.isArray(p.Session_Logs) ? p.Session_Logs : []; const iso = (x) => String(x && x.toISODate ? x.toISODate() : (x || '''')).slice(0, 10); const ds = L.map((l) => iso(l && l.date)).filter((d) => /^\d{4}-\d{2}-\d{2}$/.test(d)).sort(); const d = ds.length ? ds[ds.length - 1] : iso(p.Last_Session); return d ? window.moment(d).format(''D MMMM YYYY'') : ''--'';'
    folder: ''
    hideZero: false
    subFormula: 'const L = Array.isArray(p.Session_Logs) ? p.Session_Logs : []; const n = L.length; return n ? n + (n === 1 ? '' session logged'' : '' sessions logged'') : ''nothing logged yet'';'
  - color: '#e5e7eb'
    icon: 🧭
    label: Core Value
    key: Core_Value
    type: folder_select
    options: []
    formula: ''
    folder: 02 - Planning/1. ⚖️ Alignment/1. 🧬 Identity/2. 🧭 Values & Virtues
    hideZero: true
Dashboard_Layout:
  - color: '#c084fc'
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
  - color: '#c084fc'
    icon: 🚩
    label: NEXT
    key: Next_Milestone
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 🏁
    label: WHAT CAME OF IT
    key: Outcome
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 📜
    label: BACKGROUND
    key: Background
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 🗓️
    label: Log
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    icon: 🗒️
    label: SESSIONS
    key: Session_Logs
    type: curiosity_log
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    placeholder: What happened in this session? (Press Enter to save)
  - color: '#c084fc'
    folder: ''
    options: &id001 []
    options2: &id002 []
    hideZero: false
    allowCreate: true
    icon: 📓
    label: IN THE JOURNAL
    key: ''
    type: journal_mentions
    width: 100%
    byName: true
    viaKey: Person
    hideEmpty: true
  - color: '#c084fc'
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
  - color: '#c084fc'
    folder: ''
    options: *id001
    options2: *id002
    hideZero: false
    allowCreate: true
    icon: 🧷
    label: MENTIONED HERE
    key: ''
    type: mentioned_here
    width: 100%
    hideEmpty: true
  - color: '#c084fc'
    icon: 📚
    label: RESOURCES SHARED
    key: Resources_Shared
    type: resource_grid
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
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
    hideEmpty: true
    fill: true
  - color: '#c084fc'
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
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#c084fc"
Strip_Emojis: true
Inherit_Blueprint: ""
Session_Logs:
  - date: "2025-12-10 17:40"
    text: The day after the final. He suggested the applied modelling module. I asked whether I am ready. He asked what ready would look like, and whether I had been ready in January.
  - date: "2025-12-02 21:05"
    text: After the presentations. He asked me to give a guest session next year on what the course changed at work. I said yes too quickly and he noticed.
  - date: "2025-11-18 21:10"
    text: Told him Hana had found a confounded variable in my regression. He was pleased, visibly, that someone else found it first. He said the best check is a friend with a different job.
  - date: "2025-05-06 20:55"
    text: Brought him the triage test readout before presenting it at work. He asked who is hurt at the low end. Rewrote the first slide on the tram home.
  - date: "2025-04-08 21:00"
    text: "Midterm back: 68. Office hours. He asked which questions I had read wrongly. Two of six. The mathematics was fine. The reading was tired."
  - date: "2025-01-21 21:00"
    text: First lecture. A biscuit factory, a histogram, and a man who waited a full ten seconds after asking a question. I stayed behind to ask about the reading list and got a question back.
Resources_Shared:
  - "[[📕 The Art of Statistics]]"
  - "[[📕 How to Lie with Statistics]]"
  - "[[🎬 The best stats you've ever seen]]"
  - "[[🔬 The ASA Statement on p-Values]]"
  - "[[00. Statistics for Product Decisions II Hub]]"
Resources_Shared_Urls: []
Dashboard_Prefix: MENTORSHIP
Dashboard_Prefix_Color: "#e9d5ff"
created: 2025-01-21
updated: 2025-12-16
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
