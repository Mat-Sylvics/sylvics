---
sylvics-up: "[[🩸 0. Bloodwork Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Blood Panel
Date: 2025-06-17
Time: "07:50"
Clinic: "[[🏥 Northbank Diagnostic Lab]]"
Physician: "[[Miriam Weiss]]"
Notes: |-
  The re-test [[Miriam Weiss]] asked for in February: ferritin alone, after sixteen weeks of [[💊 Iron]]. The sample goes to [[🏥 Northbank Diagnostic Lab]] and usually takes two working days. This one was back the same afternoon.

  Units: ferritin µg/L, haemoglobin g/dL.

  **Ferritin 38.** It was 14 on the [[🩸 2025-02-20 - Annual blood panel]]. Back in range.

  Blood taken at **07:50**, before the office.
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
  Dr Weiss: unremarkable. Stop the daily tablet, keep eating the way I have been, and look once more in about three months to see that it holds without help.

  It arrived on the same day as my exam result, a 74. I am not sure which pleased me more. The exam, probably, since I did more of the work.

  She also asked about the finger she had referred to physiotherapy in March. Still on [[🦾 Finger pulley return protocol]], three months in. Her only instruction was to **finish it** and not negotiate with the physiotherapist, which is why it is the protocol linked above.
Clinical_Actions:
  - text: Stop the daily iron
    completed: true
  - text: Book a follow-up for late September
    completed: true
  - text: Keep the meals list going
    completed: true
Dashboard_Prefix: BLOOD PANEL
Dashboard_Prefix_Color: "#fca5a5"
syl-icon: 🩸
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-06-17
Ferritin: 38
Hemoglobin: 13.2
updated: 2025-06-19
demo: true
cover: "[[2025-06-17 - Ferritin recheck Cover.png]]"
---

```sylvics-view
EntityDashboardHero
```
