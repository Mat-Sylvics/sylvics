---
tags:
  - routine
  - home/maintenance
Status: Paused
Next_Due: 2026-04-05
Recurrence: 1 month
Checklist:
  - text: Rag round the chain, pedal backwards until the rag stays clean
    completed: false
  - text: One drop of oil on each roller, inside of the chain
    completed: false
  - text: Run through all the gears
    completed: false
  - text: "Wipe off the excess: oil on the outside only collects grit"
    completed: false
  - text: Check the tyres while I am down there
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
Notes: Monthly from April to October, and after any ride in the rain. Bike upside down on cardboard in the yard, ten minutes.
Background: |-
  Monthly from April to October, **and after any ride in the rain**, which in October meant most rides.

  For the [[📦 City bike]], in the yard, with the bike upside down on a sheet of cardboard. Ten minutes. It is the cheap half of [[🪁 Cycling]]: a chain that is kept clean wears slowly, and the one replaced on 11 October had not been kept clean in 2024.

  Paused for the winter. I take the tram from November and the bike hangs on the wall with a freshly oiled chain it does not need.

  The bigger jobs are not mine: those are [[🔄 Bike service]].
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
syl-icon: ⛓️
created: 2025-04-13
updated: 2025-10-26
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
