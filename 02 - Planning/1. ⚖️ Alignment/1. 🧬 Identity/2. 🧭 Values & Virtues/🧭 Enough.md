---
type: value
syl-icon: ⚖️
sylvics-up: "[[🧭 0. Values Masterpage]]"
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
definition: |-
  **Choosing a number and stopping there.** Enough is not a feeling that arrives. It is a decision that has to be written down, because the feeling moves every time the number does.

  I added this value on **12 April**, the Saturday I finished [[📕 The Psychology of Money]] and wrote *18,000* on a card. Until then the sabbatical fund had a direction and no end. The note that came out of that afternoon is [[💎 Enough is a number I have to choose]].
standard: |-
  - Every pot has a target and a purpose, both in one sentence.
  - When the target is reached, the transfers stop or the purpose changes, in writing.
  - I do not raise a number in the month I reach it.
  - The same rule for work: I can name what the next title would give me that I do not have.
  - The self who keeps this rule is [[🎭 The Patient Saver]], and the sentence she says on salary day is [[💭 I am building a door, not a pile]].
violations: |-
  🚨 **October.** With the promotion case submitted, I caught myself pricing a bigger fund *in case*. In case of what was never specified.

  🚨 Subscriber counts checked more than once a day for the four days after issue 42. Two thousand four hundred and sixty people is a great many people, and I still looked for forty more.
triumphs: |-
  🏆 **The promotion question.** 14 November: not this cycle. The test of this value was whether the year was still enough without the title, and by the end of the plain week that followed it was. A 4.5 percent raise, two named gaps, a plan.

  🏆 **Jonas's flat.** He wants to buy; I want the sabbatical; the same savings cannot do both in the same year. On 28 December, with the Köln Concert on, we chose: [[📜 Take the sabbatical from September 2026]], flat hunting in 2027. Two questions that had stood open most of the year, [[❓ Sabbatical next year or the year after]] and [[❓ Buy a flat with Jonas or keep renting]], were settled in one evening because for once each of them had a number attached. Nobody won, which is how I know it was a decision.

  🏆 **29 December.** [[🎯 Fill the sabbatical fund to 18,000 euros]] reached, at 18,350. On the 21st I had done the sum that turned *six months* into *four months*, and I left the number alone.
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
Conviction: 🌱 Low
Dashboard_Header_Color: "#059669"
Dashboard_Prefix: VALUE
Dashboard_Prefix_Color: "#10b981"
tags:
  - value
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Value - Enough Banner.png]]"
created: 2025-01-18
updated: 2025-12-29
demo: true
---

```sylvics-view
EntityDashboardHero
```
