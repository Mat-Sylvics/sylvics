---
sylvics-up: "[[🩸 0. Bloodwork Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Blood Panel
Date: 2024-02-22
Time: "07:55"
Clinic: "[[🏥 Fennick Family Practice]]"
Physician: "[[Miriam Weiss]]"
Notes: |-
  Annual panel, moved from September to February this year so that it would catch vitamin D at its winter worst instead of its summer best. Fasted.

  Units: haemoglobin g/dL, ferritin µg/L, vitamin D nmol/L, TSH mIU/L, glucose and cholesterol mmol/L.

  **All in range.** Vitamin D at 64 in late February, on the winter capsule, against 41 on the [[🩸 2023-09-12 - Annual blood panel]] without it.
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
  - "[[🦾 Skin care for split tips]]"
Recommendation_Notes: |-
  [[Miriam Weiss]]: nothing to change. She mentioned that it had been a while since anyone looked at my lipids properly and suggested a fasting lipid panel later in the year, because of my father. I said yes and then took seven months to book it.

  While the cuff was on she asked about the fingertip that had split in January. I described [[🦾 Skin care for split tips]]: file the edges, balm at night, tape only to finish a session. *Carry on, then.* That is the protocol linked above, and the most climbing-specific sentence she has ever said to me.
Clinical_Actions:
  - text: Keep the winter vitamin D as it is
    completed: true
  - text: Book a fasting lipid panel
    completed: true
  - text: Same panel, same month, next year
    completed: true
Dashboard_Prefix: BLOOD PANEL
Dashboard_Prefix_Color: "#fca5a5"
syl-icon: 🩸
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-04
Hemoglobin: 13.1
Ferritin: 41
Vitamin_D: 64
TSH: 1.8
Fasting_Glucose: 4.7
Total_Cholesterol: 4.6
HDL: 1.7
B12: 395
updated: 2025-02-24
demo: true
cover: "[[2024-02-22 - Annual blood panel Cover.png]]"
Printed_Ranges:
  - key: Ferritin
    low: 15
    high: 150
---

```sylvics-view
EntityDashboardHero
```
