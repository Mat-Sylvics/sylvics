---
type: belief
sylvics-up: "[[🧠 0. Beliefs Masterpage]]"
origin: "**September 2021.** A carrier onboarding wizard: nine months of work, every step a customer had ever mentioned, eleven users in its first quarter. [[🕰️ The launch nobody used]] is the whole story. I did not draw the conclusion at the time. I drew it three years later, in October 2024, when Priya wanted three pilots for coverage and I argued for one: [[📜 Pilot with one customer before three]]."
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
  - sylvics-belief
core_premise: |-
  A small thing that exists teaches me more, earns more trust and leaves more doors open than a large thing that is still mine alone. **Size is a cost. Being finished is the asset.**

  It is not modesty, and it is not a taste for small things. It is what I have observed: the finished small thing gets used, corrected and built on, and the unfinished big one gets defended. The longer form of the argument is [[💎 A finished small thing teaches more than an unfinished large one]], and the value it serves is [[🧭 Finish]].

  As a rule to act on, it is [[⚓ Prefer the finished small thing]]. As a self, it is [[🎭 The Finisher]]. As a sentence for a Wednesday night with a draft open, it is [[💭 I ship the draft]].
daily_application: |-
  - Before a plan exists, I write the version that could be in someone's hands **in a fortnight**.
  - One pilot customer, properly watched, before three. [[📂 Exceptions Inbox pilot with Kestrel Cargo]] produced one finding (the list was too long to use) and that finding became the triage feature.
  - One idea per issue. When the launch week left me nothing, the issue was 400 words and it went.
  - At home: one shelf, then the next shelf. Not *the office*.
  - In review meetings: *what is the smallest piece of this a dispatcher could use on Monday?*
would_change_mind: If a small first version hides the real problem a second time, the way the Kestrel pilot hid the scaling problem, the rule needs a size test written into it. And if the book is still not started by next autumn, this belief is costing me and I should say so in writing.
counter_argument: |-
  **Some things only work at full size.** A bridge two thirds of the way across is not two thirds of a bridge. A triage model trained on one customer's exceptions is not a third of a product: the February review found the pilot had been the right call *and* had hidden a scaling problem, which is exactly what a small thing cannot show you. The load test failed at a third of the volume.

  And there is the book. A short book is still a thing that takes four months of doing nothing else, and I notice that *prefer the small finished thing* is a very convenient belief for someone who has not yet started it. If this belief is ever costing me, it is there.

  It is a cousin of [[🧠 The tool is never the problem]], and shares its weakness: both are easiest to believe about other people's projects.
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
Belief_Status: 🟢 Core
Dashboard_Prefix: BELIEF
Dashboard_Prefix_Color: "#ec4899"
tags:
  - belief
syl-icon: 🧱
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Belief - A finished small thing beats an unfinished big one Banner.png]]"
created: 2024-12-29
updated: 2025-12-30
demo: true
---

```sylvics-view
EntityDashboardHero
```
