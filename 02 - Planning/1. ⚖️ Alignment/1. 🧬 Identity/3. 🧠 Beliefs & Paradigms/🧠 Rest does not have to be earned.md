---
type: belief
sylvics-up: "[[🧠 0. Beliefs Masterpage]]"
origin: |-
  Two pieces of evidence, both of which I would have preferred not to collect.

  **The finger.** 15 March, the day after my birthday and four days after the launch: a pop on a small yellow crimp. A mild strain, no rupture, and six months of slabs and straps under [[🦾 Finger pulley return protocol]]: [[🩹 2025-03-15 - Left ring finger A2 pulley strain]]. I had not rested because I had not *finished* anything yet. The finger did not care.

  **July.** Three flat weeks in which I worked every day and produced nothing. I had not earned a break, so I did not take one, so I had a worse one.
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
  - sylvics-belief
core_premise: |-
  **Rest is not a wage.** I do not have to finish something, hurt something or deserve something before I am allowed to stop.

  Of all my beliefs this is the one I hold least firmly. I can argue for it. I act on it about four days in ten. The better-argued version is [[💎 Rest is part of the programme and not a reward for it]], and the value it props up is [[🧭 Rest]].
daily_application: |-
  - The deload week is done as written. The first one was an experiment, and it worked: [[🧪 A deload week on purpose]].
  - When I am ill I am ill. (October: partial credit. I did an assignment from the sofa.)
  - I say [[💭 I rest without earning it]] on the stairs after the gym, when I am deciding whether to add a second session.
  - A holiday needs no justification paragraph in the weekly review.
  - On the wall, the self who has to live by this is [[🎭 The Careful Climber]]: she comes down from a problem with one attempt left in her.
would_change_mind: A bad month where unearned rest turns into drift, the July weeks again, with no plan and no end. If the working answer (rest is planned and has an end) does not survive that, the belief needs a new one.
counter_argument: |-
  The other voice is not stupid. Much of what I am proud of this year came from **not** resting when I felt like it: 112 lifting sessions, a statistics course in the evenings, an issue sent a week late instead of never. If rest never has to be earned, what distinguishes it from the July weeks, which had no effort in them and no rest either?

  My working answer: rest is planned and has an end; drift is neither. I am not sure the answer survives a bad month.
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
Belief_Status: 🟠 Challenged
Dashboard_Prefix: BELIEF
Dashboard_Prefix_Color: "#ec4899"
tags:
  - belief
syl-icon: 🛋️
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Belief - Rest does not have to be earned Banner.png]]"
created: 2025-03-30
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero
```
