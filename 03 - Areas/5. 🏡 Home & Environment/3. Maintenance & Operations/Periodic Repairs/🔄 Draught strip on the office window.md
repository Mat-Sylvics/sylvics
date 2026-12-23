---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-10-24
Recurrence: 1 year
Checklist:
  - text: Peel off last year's strip and clean the rebate with spirit
    completed: false
  - text: Measure each side; cut the foam 5 mm long
    completed: false
  - text: Press in from the hinge side, corners butted
    completed: false
  - text: "Close the window on a strip of paper: it should not pull out"
    completed: false
  - text: Check the bottom corner after the first frost
    completed: false
cssclasses:
  - dashboard
sylvics-fullscreen: true
sylvics-up: "[[2. Repair Hub]]"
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
Notes: Yearly, in late October before the cold. 9 mm foam strip, 4.20 metres; test the bottom hinge corner with the paper.
Background: |-
  **25 October**, the second weekend of [[🛠️ Draught-proof the windows]], before winter and before I had to work in there in a coat.

  The spare room has the worst window in the flat: an old timber casement facing north-east, and my left shoulder sits 60 cm from it on Mondays and Fridays. [[📂 Home office in the spare room]] gave the room a desk and a lamp and did nothing about the cold, because it was finished in June.

  Self-adhesive foam strip, 9 mm, 4.20 metres for the one window. It compresses flat within a winter, so this is yearly.

  Result on the paper test: three sides hold, the bottom hinge corner does not quite.

  **Strip used:** 4.2 metres.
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
Dashboard_Prefix: REPAIR
Dashboard_Prefix_Color: "#fed7aa"
syl-icon: 🪟
created: 2025-10-25
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
