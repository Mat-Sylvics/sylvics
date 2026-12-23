---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-01-02
Recurrence: 3 days
Checklist:
  - text: Gym kit and towels, 40 degrees
    completed: false
  - text: Everything else, 30 degrees
    completed: false
  - text: Hang on the rack in the spare room, window ajar
    completed: false
  - text: Fold and put away before the next load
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
Notes: Wednesday evening and Sunday morning. Cottons at 40, half a cap of liquid and no more.
Background: |-
  Twice a week: **Wednesday evening and Sunday morning**. Gym kit cannot wait longer than that, as I learned in 2023.

  - [[📦 Washing machine]], cottons at 40, half a cap of [[📦 Laundry liquid]].
  - The drying rack moved back into the spare room in October, which undoes a little of the home office. It is a rented flat with no tumble dryer.

  The unchecked line is unchecked every week.

  **Time it takes:** about 15 minutes of actual work per load.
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
syl-icon: 👕
created: 2025-01-05
updated: 2025-12-18
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
