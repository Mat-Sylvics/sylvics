---
sylvics-up: "[[🩸 0. Bloodwork Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Blood Panel
Date: 2023-09-12
Time: 08:05
Clinic: "[[🏥 Fennick Family Practice]]"
Physician: "[[Miriam Weiss]]"
Notes: |-
  Routine annual panel, fasted, at [[🏥 Fennick Family Practice]] before work. Six months into lifting three mornings a week, a year and a half into climbing, and feeling fine.

  Units as on the lab sheet: haemoglobin g/dL, ferritin µg/L, vitamin D nmol/L, TSH mIU/L, glucose and cholesterol mmol/L.

  - **Vitamin D 41**, on the low side. It was 58 the September before.
  - Everything else in range and dull.

  The odd part is the timing. September is when the number should be at its best, after the summer. I had spent that particular summer indoors with a roadmap, and I had been taking a multivitamin every morning for twenty months. Neither seems to have helped.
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
  - "[[🦾 Lower back return to lifting]]"
Recommendation_Notes: |-
  [[Miriam Weiss]], after reading the whole sheet and the two before it:

  1. Low side, **not a deficiency**, and common at this latitude.
  2. A daily vitamin D capsule from October through April.
  3. Re-test that one marker in about ten weeks, to see that it has moved.

  She did not say anything about the multivitamin. I drew my own conclusion in the pharmacy queue and stopped it the same week I started [[💊 Vitamin D]], on 1 October.

  *What one doctor suggested to me. Not advice to a reader.*

  One addition from the same appointment: she asked about the back I had tweaked in May, and said to keep the hinge drills from [[🦾 Lower back return to lifting]] in the warm-up for good. They are still there, which is why that plan is linked above.

  **Questions for next visit**

  Written on the back of the appointment card and taken to the recheck in December:

  - If it comes back in range, do I stop in spring or carry on all year?
  - Is one low-ish reading in September a pattern or just a summer spent at a desk?
  - Should vitamin D simply be on the annual request from now on? *(Answer, in December: yes.)*
Clinical_Actions:
  - text: Buy the capsules and start on 1 October
    completed: true
  - text: Book the vitamin D recheck for mid December
    completed: true
  - text: Stop the multivitamin
    completed: true
  - text: Get outside at lunch before the clocks change
    completed: false
Dashboard_Prefix: BLOOD PANEL
Dashboard_Prefix_Color: "#fca5a5"
syl-icon: 🩸
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-03
Hemoglobin: 13.2
Ferritin: 40
Vitamin_D: 41
TSH: 1.9
Fasting_Glucose: 4.8
Total_Cholesterol: 4.6
HDL: 1.7
updated: 2025-01-12
demo: true
cover: "[[2023-09-12 - Annual blood panel Cover.png]]"
Printed_Ranges:
  - key: Ferritin
    low: 15
    high: 150
---

```sylvics-view
EntityDashboardHero
```
