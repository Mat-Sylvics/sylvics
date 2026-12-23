---
type: belief
sylvics-up: "[[🧠 0. Beliefs Masterpage]]"
origin: |-
  My first summer at [[🏢 Halden Freight Systems]], 2020. New job, everyone remote, nobody able to see anyone work. The only visible signal was the calendar, so I filled mine. By June I had nineteen recurring meetings and a reputation for being *across everything*.

  Nobody told me to. That is what makes it a belief and not a policy.
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
  - sylvics-belief
core_premise: |-
  A full calendar is proof of value. If every hour is taken, I must be needed, and if I am needed, I am safe.

  **Kept as a warning**, not as history. It still fires on any Monday with a free afternoon.
daily_application: |-
  How it ran, for about four years:

  - Say yes to the meeting, decide later whether it mattered.
  - Answer within the hour.
  - Treat an empty afternoon as a fault to be reported.

  It was the working creed of [[🎭 The Productivity Machine]].
would_change_mind: Nothing now. It was overcome by the 2021 wizard and a year of evidence. It would come back the day a full calendar starts to feel like safety again, which is why it is kept here.
counter_argument: |-
  The 2021 onboarding wizard is the counter-argument. I was never busier than in the months I built it, and eleven people used it.

  A person who is always busy is hiding a queue, the same as a team is: [[💎 Local efficiency can lower the output of the whole]]. What replaced this is smaller and harder to fake: [[🧠 A finished small thing beats an unfinished big one]].

  > [!warning] Where it still shows
  > The week of 10 February 2025. No walks, no writing, long days, and a private sense of being indispensable. I was mostly being late.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#f472b6"
Header_Schema:
  - color: "#f472b6"
    icon: 🚦
    label: Status
    key: Belief_Status
    type: select
    options:
      - 🟢 Core
      - 🟡 Developing
      - 🟠 Challenged
      - 📦 Overcome / Discarded
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📓
    label: Days Observed
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let c = 0; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) c++; } return c + (c === 1 ? ' day' : ' days');"
    folder: ""
    hideZero: false
  - color: "#f59e0b"
    icon: ⚡
    label: Challenged
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let c = 0, o = 0; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) o++; if (x.paradigms_challenged && String(x.paradigms_challenged).includes(n)) c++; } return c ? c + ' of ' + o + (o === 1 ? ' day' : ' days') : (o ? 'None of ' + o : 'Not yet');"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Last Observed
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let last = ''; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) { const d = String(x.file.name).slice(0, 10); if (d > last) last = d; } } if (!last) return 'Not yet'; const m = window.moment(last, 'YYYY-MM-DD'); return m.isValid() ? m.format('DD MMMM YYYY') : last;"
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#f472b6"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 💡
    label: CORE PREMISE
    key: core_premise
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🌱
    label: WHERE IT CAME FROM
    key: origin
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔄
    label: DAILY APPLICATION
    key: daily_application
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🧪
    label: WHAT WOULD CHANGE MY MIND
    key: would_change_mind
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🗣️
    label: COUNTER-ARGUMENT
    key: counter_argument
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔎
    label: Evidence
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🕰️
    label: MEMORIES
    key: ""
    type: historical_evidence
    folder: 02 - Planning/1. ⚖️ Alignment/1. 🧬 Identity/4. 🕰️ Roots & Memories
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: true
  - color: "#f472b6"
    icon: 📓
    label: DAYS OBSERVED
    key: ""
    type: belief_evidence
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Belief_Status: 📦 Overcome / Discarded
Dashboard_Prefix: BELIEF
Dashboard_Prefix_Color: "#ec4899"
tags:
  - belief
  - archived
syl-icon: 🐝
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Belief - Being busy means being useful Banner.png]]"
created: 2025-01-04
updated: 2025-03-23
archived: 2025-03-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
