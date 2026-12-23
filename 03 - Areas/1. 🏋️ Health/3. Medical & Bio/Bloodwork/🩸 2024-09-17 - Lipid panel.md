---
sylvics-up: "[[🩸 0. Bloodwork Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Type: Blood Panel
Date: 2024-09-17
Time: "07:45"
Clinic: "[[🏥 Fennick Family Practice]]"
Physician: "[[Miriam Weiss]]"
Notes: |-
  The fasting lipid panel [[Miriam Weiss]] suggested in February ([[🩸 2024-02-22 - Annual blood panel]]) **because of my father**. I booked it seven months late and then slept badly the night before, which says more about me than about my cholesterol.

  Blood taken at 07:45 after twelve and a half hours without food. I walked straight to the bakery afterwards.

  Units: all mmol/L, with the ratio as the lab prints it.

  - Total cholesterol 4.6
  - LDL 2.6
  - HDL 1.7
  - Triglycerides 0.8

  **All in range**, and very close to the 2019 baseline. Five years, a different decade of my life, three mornings a week under a barbell, and the numbers have hardly moved in either direction.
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
  - "[[🦾 Wrist deload]]"
Recommendation_Notes: |-
  Dr Weiss rang herself. Her summary, as near as I wrote it down:

  - In range, with nothing in it to treat or to worry about.
  - Family history is a reason to *look* every few years. It is not a result.
  - Repeat in three years unless something changes.

  I had started [[💊 Omega-3]] capsules two weeks before the test, off my own bat. She did not comment on them then. When I listed them at the February 2025 check she asked what they were for, and with this sheet in front of us I had no answer. **I stopped them in March.** A clean panel is part of why.

  *My numbers and my doctor's view of them. Nothing here is advice.*

  On the same call she asked after the wrist I had rested in July. Fine by then. Her view was that [[🦾 Wrist deload]] is worth keeping as a standing plan for the next time it complains, hence the link above. Nothing in the lipids themselves called for a protocol.

  **Questions for next visit**

  For the repeat, pencilled in for autumn 2027:

  1. Is there anything about my father's history she would want me to find out from Mum while I still can?
  2. Does lifting change what a normal reading looks like for me?
  3. Would she rather I asked before adding a supplement in the fortnight before a test? *(I know the answer.)*
Clinical_Actions:
  - text: Note the repeat for autumn 2027
    completed: true
  - text: Tell Ines the numbers, since it is her family history too
    completed: true
  - text: Decide whether the omega-3 capsules are for anything
    completed: true
  - text: Ask Mum what she knows, gently
    completed: false
Dashboard_Prefix: BLOOD PANEL
Dashboard_Prefix_Color: "#fca5a5"
syl-icon: 🩸
Centered_Title: true
Title_Without_Date: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-05
Total_Cholesterol: 4.6
LDL: 2.6
HDL: 1.7
Triglycerides: 0.8
Non_HDL: 2.9
Total_HDL_Ratio: 2.7
updated: 2025-03-09
demo: true
cover: "[[2024-09-17 - Lipid panel Cover.png]]"
---

```sylvics-view
EntityDashboardHero
```
