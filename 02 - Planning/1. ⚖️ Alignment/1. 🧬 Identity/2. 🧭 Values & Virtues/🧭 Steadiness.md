---
type: value
syl-icon: ⚓
sylvics-up: "[[🧭 0. Values Masterpage]]"
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
definition: |-
  **Being the same person on a bad week.** Not cheerful, not unbothered: the same. The walk still happens, the call still gets made, the card for tomorrow still gets written.

  This is my mother's value more than mine. [[Agnes Castellan]] did thirty-one years at a library desk and I cannot remember her arriving in a mood. I am learning it as an adult, the way you learn a language late: correct, slow, with an accent.
standard: |-
  - On a bad day the plain routine is the plan. [[🔹 Walk before screens]] first; everything else is negotiable after that.
  - I do not make decisions about the system, the job or the fund on a day rated 4 or lower.
  - Ten minutes of sitting still, twice a week, with a sceptical eyebrow: [[🪷 Ten-minute sit]].
  - I say how bad it is and for how long, once, and then I do the next small thing.
violations: |-
  🚨 **The week of 10 February.** The load test failed on the Tuesday and I let go of the things that hold me up one after another: three walks, most of the writing, a cancelled climb, takeaway. Week score 4.6. The crisis was real. Abandoning the routine was a choice, and it made the crisis longer.

  🚨 **Mid-July.** Flat, not sad. I kept turning up to work and stopped turning up to everything else.
triumphs: |-
  🏆 **October and November.** A cold from the Hamburg train (11 to 19 October), then the promotion answer on 14 November: not this cycle. What carried both was nothing clever. The loop when I could breathe, soup, the Sunday call, the gym on Monday. Three days after the no I squatted 85 kg, and four days after that I pulled 115. The routine did not know I had been turned down.

  🏆 **27 July.** [[🍿 Perfect Days]] at the Tannery, the afternoon the flat weeks started to lift. A man cleans toilets with total attention and is, as far as I can tell, fine. I walked home the long way.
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
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Value - Steadiness Banner.png]]"
created: 2024-12-29
updated: 2025-11-30
demo: true
---

```sylvics-view
EntityDashboardHero
```
