---
sylvics-up: "[[🩸 0. Bloodwork Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Blood Panel
Date: 2025-09-23
Time: "07:40"
Clinic: "[[🏥 Fennick Family Practice]]"
Physician: "[[Miriam Weiss]]"
Notes: |-
  Three months after I stopped the daily [[💊 Iron]]. The question was whether the June number was mine or the tablets'.

  Estuary loop first, then blood at **07:40** at the practice, the first appointment of the day, with the nurse still taking her coat off. Not fasted, and no need to be. Eggs on rye afterwards, with some feeling. Then a full day at Quay House and lecture 12 in the evening, with the result arriving in between: it came through by four, and I read it at my desk between two meetings.

  Units: ferritin µg/L, haemoglobin g/dL.

  - **Ferritin 44.** Holding in range, a little above the [[🩸 2025-06-17 - Ferritin recheck]].
  - Haemoglobin 13.4, the best it has read all year.

  **Ferritin this year**

  - **23 September 2025:** 44 µg/L. Fourteen weeks without the tablet.
  - **17 June 2025:** 38 µg/L. End of the sixteen-week course.
  - **20 February 2025:** 14 µg/L. The annual panel, in the bad fortnight.
  - **22 February 2024:** 41 µg/L. For reference: a year earlier, before any of this.
Header_Schema:
  - color: "#ef4444"
    icon: 📅
    label: Date
    key: Date
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🕒
    label: Time
    key: Time
    type: time
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏥
    label: Clinic
    key: Clinic
    type: folder_select
    options: []
    formula: ""
    folder: 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/9. Health & Medical
    hideZero: true
  - color: "#e5e7eb"
    icon: 🩺
    label: Physician
    key: Physician
    type: folder_select
    options: []
    formula: ""
    folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/👤 Contacts
    hideZero: true
Dashboard_Layout:
  - color: "#ef4444"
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
  - color: "#ef4444"
    icon: 🔬
    label: RESULTS
    key: lab_results
    type: lab_results
    folder: 🩸 0. Bloodwork Masterpage
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#ef4444"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#ef4444"
    icon: 🩺
    label: PHYSICIAN ADVICE
    key: Recommendation_Notes
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#ef4444"
    icon: ☑️
    label: NEXT STEPS
    key: Clinical_Actions
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#ef4444"
    icon: 🦾
    label: RECOMMENDED PROTOCOLS
    key: Recommendation_Protocols
    type: link_list
    folder: 03 - Areas/1. 🏋️ Health/3. Medical & Bio/Recovery Protocols
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#ef4444"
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
  - color: "#ef4444"
    icon: 🩸
    label: OTHER PANELS
    key: ""
    type: lab_panels
    folder: 🩸 0. Bloodwork Masterpage
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#ef4444"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#ef4444"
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
Strip_Emojis: true
Dashboard_Header_Color: "#ef4444"
tags:
  - health
  - bloodwork
Recommendation_Protocols:
  - "[[🦾 Finger pulley return protocol]]"
Recommendation_Notes: |-
  [[Miriam Weiss]] sent a two-line message through the practice portal: holding, nothing to restart, see you at the annual panel in February.

  That closes it, as far as anything about a body closes. For my own record, what was different between February and now:

  1. Sixteen weeks of tablets, finished in June.
  2. The seven meals from the list, cooked more often.
  3. A much better year from March onwards than the one I was having in February.

  I cannot weigh those three against each other and I have stopped trying. *A personal record, not advice.*

  The nurse asked after the finger that had been taped in June, and I could say *discharged on the 12th*. [[🦾 Finger pulley return protocol]] is linked above as the one plan this year's panels ran alongside. Nothing new was recommended, and for once nothing is in progress.

  **Questions for next visit**

  For the annual panel in February 2026:

  - If it drifts down again over the winter, is that simply what my training does, and is a short course each spring a reasonable pattern?
  - Is once a year enough for ferritin now, or does she want it at six months for a while?
  - The lipid repeat is due in 2027. Same visit or separate?
Clinical_Actions:
  - text: Read the result when it arrives, not during the lecture
    completed: true
  - text: Leave the remaining tablets in the cabinet
    completed: true
  - text: Book the February 2026 annual panel
    completed: false
Dashboard_Prefix: BLOOD PANEL
Dashboard_Prefix_Color: "#fca5a5"
syl-icon: 🩸
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-09-23
Ferritin: 44
Hemoglobin: 13.4
updated: 2025-09-25
demo: true
cover: "[[2025-09-23 - Ferritin follow-up Cover.png]]"
Printed_Ranges:
  - key: Ferritin
    low: 15
    high: 150
---

```sylvics-view
EntityDashboardHero
```
