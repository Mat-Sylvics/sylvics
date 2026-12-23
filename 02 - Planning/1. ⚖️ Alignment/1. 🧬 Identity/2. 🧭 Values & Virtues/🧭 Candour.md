---
type: value
syl-icon: 🗣️
sylvics-up: "[[🧭 0. Values Masterpage]]"
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
definition: |-
  **Saying the true thing in the room, kindly and early.** All three parts matter. In the corridor afterwards it is gossip. Without kindness it is a performance. Late, it is an alibi.

  It costs me sleep, and now and then a colleague's good opinion for a quarter. What it buys is that when I say something is ready, people believe me. Whether early honesty is a kindness or a way of getting it over with is a fair question, and I have not finished answering it: [[🏔️ On candour and kindness]].
standard: |-
  - If I think it, and it changes the decision, I say it **in the meeting where the decision is made**.
  - I say it once, plainly, with the evidence, and then I stop talking.
  - I ask for what I want out loud. Hoping to be noticed is not candour, it is a wish.
  - Bad news goes to the person it concerns before it goes to anyone else.
  - The practice ground is [[♦️ Hard conversations]], and the sentence I carry into the room is [[💭 I ask the question in the room]].
  - The belief underneath all of this is [[🧠 Asking is not the same as demanding]], and the first time I saw it done well is a memory: [[🕰️ Leona's red pen]].
violations: |-
  🚨 **July, three weeks.** Katarina became my manager on the 1st. From then until the 24th I was polite, prepared and entirely silent about the one thing I wanted, which was the group role. I answered her questions about numbers and asked none of my own. Three one-to-ones' worth of *fine, thanks*. Leona ended it at lunch by asking what I was waiting to be given.

  🚨 **January.** Nadia said the load test was too gentle. I agreed with her privately and let a compromise stand in public. It failed at a third of the volume four weeks later.
triumphs: |-
  🏆 **12 February, 15:00.** Go or no-go, eleven people. I said the launch was not ready and recommended the slip, against Sales, before I knew whether Dov would back me (he did, eleven minutes late). [[2025-02-12-Wednesday]] and [[📜 Slip the launch from 18 February to 11 March]]. It was the worst day of the quarter and the one I would repeat without changes.

  🏆 **31 July.** I told Katarina I wanted the role and asked what stood in the way. She answered properly. [[☕ The frank one-to-one]].

  🏆 **14 November.** Not this cycle. I listened to the end, asked for the two gaps in writing, and did not pretend to be fine.
Header_Schema:
  - color: "#059669"
    icon: 🚦
    label: Status
    key: Value_Status
    type: select
    options:
      - 🌟 Radiant
      - 🟢 Active
      - 🟡 Flickering
      - 🔴 Dormant
      - ⚠️ Compromised
      - 📦 Archived
    formula: ""
    folder: ""
    hideZero: false
  - color: "#a78bfa"
    icon: 🫀
    label: Conviction
    key: Conviction
    type: select
    options:
      - 🔥 High
      - 🌗 Medium
      - 🌱 Low
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📓
    label: Days Lived
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let c = 0; for (const x of dv.pages('#type/daily-note')) { if (x.values_engaged && String(x.values_engaged).includes(n)) c++; } return c + (c === 1 ? ' day' : ' days');"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Last Lived
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let last = ''; for (const x of dv.pages('#type/daily-note')) { if (x.values_engaged && String(x.values_engaged).includes(n)) { const d = String(x.file.name).slice(0, 10); if (d > last) last = d; } } if (!last) return 'Not yet'; const m = window.moment(last, 'YYYY-MM-DD'); return m.isValid() ? m.format('DD MMMM YYYY') : last;"
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#059669"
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
  - color: "#059669"
    icon: 🧭
    label: WHAT IT MEANS
    key: definition
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#059669"
    icon: 📏
    label: STANDARD
    key: standard
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#059669"
    icon: 🚨
    label: VIOLATIONS
    key: violations
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#059669"
    icon: 🏆
    label: TRIUMPHS
    key: triumphs
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#059669"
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
  - color: "#059669"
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
  - color: "#059669"
    icon: 📓
    label: DAYS LIVED
    key: ""
    type: value_telemetry
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#059669"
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
  - color: "#059669"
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
  - color: "#059669"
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
Value_Status: 🟡 Flickering
Conviction: 🌗 Medium
Dashboard_Header_Color: "#059669"
Dashboard_Prefix: VALUE
Dashboard_Prefix_Color: "#10b981"
tags:
  - value
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Value - Candour Banner.png]]"
created: 2024-12-29
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
