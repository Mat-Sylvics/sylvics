---
type: value
syl-icon: 🏁
sylvics-up: "[[🧭 0. Values Masterpage]]"
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
definition: |-
  **A thing counts when someone else can use it.** Until then it is a plan, a draft or a hobby, and I have had plenty of all three.

  I hold this one because my natural failure is not laziness. It is generosity towards the unfinished: one more feature, one more pass, one more system to hold the notes for the thing I am not writing. Finishing is how I find out whether I was right, and it is the only way anybody else finds out at all. It is the value [[🎭 The Finisher]] is made of, and the belief underneath it is [[🧠 A finished small thing beats an unfinished big one]].
standard: |-
  **One finished thing a week.** An issue, a memo, a shelf, a decision written down. It has to leave my hands.

  - Before a plan, the smallest version a stranger could use.
  - *Almost done* is not a status. It is either with a reader or it is not.
  - If a date moves, I say so that day, to the person, with the new date.
  - No sixth thing while one of the five is one sitting from done.
  - Late and sent beats on time and imaginary. See [[⚓ Prefer the finished small thing]].
violations: |-
  🚨 **14 to 27 July.** A fortnight with nothing shipped. Not the newsletter (I decided on the 16th to skip the 17 July issue), not the roadmap, not a letter to Freya. I worked every day and could not have told you on what. It was 34 degrees in the flat and nothing was wrong. I do not count the skipped issue as the violation, since skipping it was a decision. The violation was the thirteen days of pretending something was about to be finished.

  🚨 **The cable tray.** Three weeks in May for a thing the wrong width. Small, but the home office waited on it.

  > [!note]
  > The count for [[🎯 Publish 24 issues of Slack in the System]] ended at 23 because of that July fortnight. I have left the number where it is.
triumphs: |-
  🏆 **27 February.** Issue 34 was due on the 20th and I missed it, the first miss since 2023. I sent it a week late rather than never, and it told the story of the slipped launch straight ([[2025-02-27-Thursday]]). Thirty-one replies. *A week late is still late*, I wrote that night, and both halves are true.

  🏆 **13 March.** A 400-word issue two days after a launch and a 02:40 rollback. It was the shortest thing I published all year and the proof of [[💎 A finished small thing teaches more than an unfinished large one]].

  🏆 **26 September, 16:10.** The promotion case, submitted on a Friday afternoon instead of polished over a weekend.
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
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Value - Finish Banner.png]]"
created: 2024-12-29
updated: 2025-12-18
demo: true
---

```sylvics-view
EntityDashboardHero
```
