---
type: value
syl-icon: 🔪
sylvics-up: "[[🧭 0. Values Masterpage]]"
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
definition: |-
  **Doing the ordinary thing properly**: a memo, a deadlift, a braise. Craft is care in the part nobody checks.

  It is the least dramatic of my values and the one I inherited twice, from a father who logged every crane repair and a mother who would not shelve a book with a torn label. The film that says it best is [[🍿 Jiro Dreams of Sushi]], which I watched the weekend after my birthday dinner at Emil's counter and have not stopped thinking about.

  **Where I learned it.** Three places, none of them an office.

  - **The quay.** Dad's repair notebooks, which I re-read in May: [[🕰️ My father's repair notebooks]].
  - **The library desk.** A date stamp has to be straight or the next person cannot read it: [[🕰️ Saturdays behind the library desk]].
  - **Emil's counter**, on 15 March, watching a man wipe a plate rim that was already clean.
standard: |-
  **One thing a day done slower than necessary.**

  - The memo read aloud once before it goes. See [[♦️ Writing clearly]].
  - The warm-up sets done as carefully as the heavy one.
  - The onions given the time they want, which is more than I want. [[Emil Reuter]] explains a technique in one sentence and then makes me do it; that is the right ratio. See [[🪁 Cooking]].
  - Salt earlier.
violations: |-
  🚨 The release notes in the launch week: accurate, joyless, written at 23:00. Yuki rewrote my second paragraph and it was better.

  🚨 Any week when dinner comes out of a box three nights running. February had two of those.

  🚨 Assignment 2, handed in a day late on 13 May with a chart I had not labelled.
triumphs: |-
  🏆 The slip memo of 12 February. One page, written until midnight, and nobody had to ask what it meant.

  🏆 The office, finished on 14 June: a room where every cable has somewhere to be.

  🏆 Leeks, braised properly, at the third attempt, with Emil's correction applied and not argued with.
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
Value_Status: 🟢 Active
Conviction: 🔥 High
Dashboard_Header_Color: "#059669"
Dashboard_Prefix: VALUE
Dashboard_Prefix_Color: "#10b981"
tags:
  - value
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Value - Craft Banner.png]]"
created: 2024-12-29
updated: 2025-08-10
demo: true
---

```sylvics-view
EntityDashboardHero
```
