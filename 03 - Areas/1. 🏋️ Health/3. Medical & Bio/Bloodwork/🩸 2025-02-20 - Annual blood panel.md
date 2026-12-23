---
sylvics-up: "[[🩸 0. Bloodwork Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Blood Panel
Date: 2025-02-20
Time: "07:50"
Clinic: "[[🏥 Fennick Family Practice]]"
Physician: "[[Miriam Weiss]]"
Notes: |-
  Routine annual panel, fasted, blood taken at the practice before work. It happened to fall in the worst fortnight of the winter, which is the only reason I looked at the results twice.

  Units as on the lab sheet: haemoglobin g/dL, ferritin µg/L, vitamin D nmol/L, TSH mIU/L, glucose and cholesterol mmol/L.

  - **Ferritin 14**, below the practice's range. Everything else in range.
  - Haemoglobin still normal, so this is low stores, not anaemia.
  - Vitamin D fine: the winter dose is doing its job.

  I had put the tiredness down to the launch. Some of it was the launch.

  **Compared with last year**

  Against [[🩸 2024-02-22 - Annual blood panel]], when everything was in range:

  - **Ferritin:** comfortably in range a year ago, **14** now. The only line that moved.
  - **Haemoglobin:** a little lower, still normal.
  - **Vitamin D:** slightly better, thanks to the winter dose.

  A year of three lifting sessions a week and not much red meat. *Not a mystery.*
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
  - "[[🦾 Stiff neck reset]]"
Recommendation_Notes: |-
  [[Miriam Weiss]] read the whole sheet before saying anything, as she does. Her view, as I wrote it down that afternoon:

  1. Low stores, common in women who train; nothing alarming.
  2. A daily iron supplement for sixteen weeks, then a re-test of ferritin alone.
  3. No need to change training.

  A personal record of one conversation, not advice to anybody. Started [[💊 Iron]] on 24 February.

  One thing unrelated to the blood: when she asked how I was sleeping I mentioned the neck from November. She said to keep going with [[🦾 Stiff neck reset]], screen at eye height included, and that is the protocol linked above. The ferritin itself got a prescription, not a protocol.
Clinical_Actions:
  - text: "Collect the prescription and start [[💊 Iron]]"
    completed: true
  - text: Book the ferritin re-test for mid June
    completed: true
  - text: Write down the meals I already cook that help
    completed: true
  - text: "Re-test done 17 June: back in range"
    completed: true
Dashboard_Prefix: BLOOD PANEL
Dashboard_Prefix_Color: "#fca5a5"
syl-icon: 🩸
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-02-20
Hemoglobin: 12.6
Ferritin: 14
Vitamin_D: 71
TSH: 1.8
Fasting_Glucose: 4.7
Total_Cholesterol: 4.5
HDL: 1.7
B12: 410
updated: 2025-06-17
demo: true
cover: "[[2025-02-20 - Annual blood panel Cover.png]]"
Printed_Ranges:
  - key: Ferritin
    low: 15
    high: 150
---

```sylvics-view
EntityDashboardHero
```
