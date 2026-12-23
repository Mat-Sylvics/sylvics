---
sylvics-up: "[[🩸 0. Bloodwork Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Blood Panel
Date: 2022-09-20
Time: "08:10"
Clinic: "[[🏥 Fennick Family Practice]]"
Physician: "[[Miriam Weiss]]"
Notes: |-
  Routine annual panel in my **first year of climbing**. I had started at Chalkline that spring and half expected the results to show it somehow, as though a blood test could detect enthusiasm.

  Units: haemoglobin g/dL, ferritin µg/L, vitamin D nmol/L, TSH mIU/L, glucose and cholesterol mmol/L. Vitamin D was added to the request this year for the first time.

  - All in range.
  - Vitamin D at 58 after a summer spent largely outdoors. Remember this number.
  - Ferritin a little under last year's and nobody, including me, thought anything of it.

  Blood at **08:10**, fasted, and at my desk by nine.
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
  - "[[🦾 Jammed thumb rest and taping]]"
Recommendation_Notes: |-
  [[Miriam Weiss]]: in range, nothing to act on, see you next year. It took four minutes.

  I was nine months into a daily [[💊 Multivitamin]] at the time and told her so. She wrote it down without comment. The panel before I started it looked the same as this one ([[🩸 2021-09-14 - New patient blood panel]]), which I noticed only when I typed both into the vault side by side.

  Under *anything else?* I mentioned the thumb I had jammed at the wall in June. Long healed. She had me make a fist, said the ten days in [[🦾 Jammed thumb rest and taping]] had been the right call, and told me to do the same again rather than climb through the next one. That is the recommendation linked above, and the only one of the visit.
Clinical_Actions:
  - text: Book the 2023 panel
    completed: true
  - text: Nothing else. Genuinely nothing
    completed: true
Dashboard_Prefix: BLOOD PANEL
Dashboard_Prefix_Color: "#fca5a5"
syl-icon: 🩸
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-02
Hemoglobin: 13.4
Ferritin: 39
Vitamin_D: 58
TSH: 1.9
Fasting_Glucose: 4.6
Total_Cholesterol: 4.5
HDL: 1.7
updated: 2025-01-12
demo: true
cover: "[[2022-09-20 - Annual blood panel Cover.png]]"
Printed_Ranges:
  - key: Ferritin
    low: 15
    high: 150
---

```sylvics-view
EntityDashboardHero
```
