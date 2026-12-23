---
sylvics-up: "[[🩸 0. Bloodwork Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Blood Panel
Date: 2019-10-03
Time: "08:30"
Clinic: "[[🏥 Northbank Diagnostic Lab]]"
Physician: ""
Notes: |-
  The first full panel I ever asked for. I was 28 and it was six months after my father, Tomas Castellan, died ([[🕰️ The phone call in March 2019]]). That autumn I was doing the sensible things one at a time: six counselling sessions, a first trip with Jonas, and this.

  Nobody had told me to. I wanted a sheet of paper with my own numbers on it, taken on an ordinary Thursday when nothing was wrong, so that there would be something to compare against later. Filed here in December 2024 from the paper copy, which had been in the same folder as my tenancy agreement for five years.

  Units as printed: haemoglobin g/dL, ferritin µg/L, TSH mIU/L, glucose and all lipids mmol/L. Fasted.

  - **Everything in range.**
  - Lipids are the lines I had asked about. All unremarkable.
  - No vitamin D on this one. It had not occurred to anybody, including me.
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
Recommendation_Protocols: []
Recommendation_Notes: |-
  This was ordered by the doctor I was registered with before the move to Lindgate Street, and the sheet carries only the laboratory's name, so that is what I have filed it under.

  What I remember of the conversation is short: nothing to treat, nothing to watch, and **lipids worth repeating every few years given the family history**. She wrote that last part on the sheet in biro, and it is the reason the later panels exist. The next full one is [[🩸 2021-09-14 - New patient blood panel]].

  *A record. One woman's numbers on one morning.*
Clinical_Actions:
  - text: Keep the paper copy somewhere I can find it
    completed: true
  - text: Repeat the lipids in a few years
    completed: true
  - text: Enter the values in the vault as the baseline
    completed: true
Dashboard_Prefix: BLOOD PANEL
Dashboard_Prefix_Color: "#fca5a5"
syl-icon: 🩸
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2024-12-30
Hemoglobin: 13.5
Ferritin: 46
TSH: 2.1
Fasting_Glucose: 4.6
Total_Cholesterol: 4.4
LDL: 2.5
HDL: 1.6
Triglycerides: 0.9
updated: 2025-01-19
demo: true
cover: "[[2019-10-03 - Baseline blood panel Cover.png]]"
---

```sylvics-view
EntityDashboardHero
```
