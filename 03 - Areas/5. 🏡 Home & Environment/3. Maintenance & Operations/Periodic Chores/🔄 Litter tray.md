---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-01-01
Recurrence: 2 days
Checklist:
  - text: Scoop
    completed: false
  - text: Top up to the line
    completed: false
  - text: Wipe the mat
    completed: false
  - text: Full change and wash the tray, first of the month
    completed: false
cssclasses:
  - dashboard
sylvics-fullscreen: true
sylvics-up: "[[1. Chore Masterpage]]"
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#fdba74"
Header_Schema:
  - color: "#fdba74"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Paused
    formula: ""
    folder: ""
    hideZero: false
Notes: Every second day, Jonas on even dates and me on odd ones. Full change on the first of the month.
Background: |-
  Alternate days, alternating people: [[Jonas Reuter]] on even dates, me on odd ones, which stops working in every month with 31 days.

  **Due on the 19th and it is the 21st.** We each believe it was the other's turn, and Pallet has made her view known beside the tray.

  One bag of [[📦 Cat litter]] a month.

  ### Done log

  - **17 December 2025**: Scooped. Mine.
  - **15 December 2025**: Jonas.
  - **1 December 2025**: Full change, tray washed in the bath.
Dashboard_Layout:
  - color: "#fdba74"
    icon: ☑️
    label: STEPS
    key: ""
    type: Routine Engine
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 📝
    label: NOTES
    key: Background
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 🧰
    label: EQUIPMENT AND SUPPLIES
    key: ""
    type: link_table
    folder: ""
    options:
      - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Assets
      - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Consumables
      - direction=both
      - column=Item:file
      - column=In:folder
      - column=Status:Status
      - sort=folder
      - limit=12
      - empty=No owned item or supply is linked yet.
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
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
Inherit_Blueprint: ""
Dashboard_Prefix: CHORE
Dashboard_Prefix_Color: "#fed7aa"
syl-icon: 🐾
created: 2025-01-05
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
