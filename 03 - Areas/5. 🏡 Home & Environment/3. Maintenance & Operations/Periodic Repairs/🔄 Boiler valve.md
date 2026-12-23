---
tags:
  - routine
  - home/maintenance
Status: Paused
Next_Due: 2026-10-03
Recurrence: 1 year
Checklist:
  - text: Turn every radiator valve fully both ways, the bathroom one first
    completed: false
  - text: Bleed the bathroom radiator and the towel rail
    completed: false
  - text: Check the pressure gauge on the boiler
    completed: false
  - text: If a valve sticks, report it to Henrik in writing, with a photograph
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
Notes: "Paused, not closed. First weekend of October: turn every radiator valve fully both ways, before it matters."
Background: |-
  **Reported 4 December, fixed 15 December. Eleven days.**

  The valve that feeds the bathroom radiator and the towel rail stuck shut on the first properly cold week of the year. The rest of the flat was fine. The bathroom was 13 degrees and Jonas took to showering at the studio.

  - 4 December: e-mailed [[Henrik Solvang]] with a photograph of the valve and the gauge.
  - 8 December: nothing, so [[📌 Chase Henrik about the boiler valve]]. That task was due on the 8th and closed on the 15th, which says it all.
  - 15 December: he answered in the morning and the plumber came the same afternoon. Forty minutes. A new valve, at his cost.

  He is fair and he is slow, and both were true again. It is his boiler, so nothing was ours to pay, and the [[🧾 District heating]] share is a flat 45 a month whether the bathroom is warm or not.

  > [!note] For next winter
  > Paused, not closed. Turn every radiator valve fully both ways on the first weekend of October, before it matters.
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
syl-icon: 🚿
created: 2025-12-04
updated: 2025-12-15
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
