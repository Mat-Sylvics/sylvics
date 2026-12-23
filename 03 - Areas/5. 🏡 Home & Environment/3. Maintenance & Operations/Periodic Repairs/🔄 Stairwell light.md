---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-01-12
Recurrence: 1 month
Checklist:
  - text: Check all three landings after dark
    completed: false
  - text: If one is out, e-mail Henrik the same day
    completed: false
  - text: Meanwhile put in a bulb of ours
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
Notes: Monthly, after dark, on the way back from the bins. All three landings, two minutes.
Background: |-
  Started on **9 November**, when [[Edith Brouwer]] fell on the dark stairs between the first and second floors. Unhurt, and furious, mostly with the stairs.

  The light on her landing had been out for some days and every one of us had walked past it. I e-mailed [[Henrik Solvang]] that evening. The stairwell is his to maintain, but a bulb is a bulb, so one of our [[📦 Spare light bulbs]] went into the fitting that night, with Jonas on the stepladder.

  Since then it is a monthly check: all three landings, after dark, on the way back from the bins. It takes two minutes. It is the sort of thing a building assumes somebody does.

  Edith's verdict was that on a ship somebody would have been put on a charge.


  > [!note] Still open
  > Ask Henrik about a longer timer on the switch: it gives you two floors of the three.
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
syl-icon: 💡
created: 2025-11-09
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
