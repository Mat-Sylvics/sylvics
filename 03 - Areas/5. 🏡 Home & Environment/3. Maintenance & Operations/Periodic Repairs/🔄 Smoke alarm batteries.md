---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-10-25
Recurrence: 1 year
Checklist:
  - text: Press the test button on both, before changing anything
    completed: false
  - text: New 9-volt battery in the hall alarm
    completed: false
  - text: New 9-volt battery in the bedroom alarm
    completed: false
  - text: Test again; apologise to Pallet
    completed: false
  - text: Vacuum the dust out of the vents
    completed: false
  - text: Write the date on the battery in marker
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
Notes: The clock-change Sunday in October. Two alarms, hall and outside the bedroom; the batteries are ours to supply.
Background: |-
  Yearly, on the **clock-change Sunday in October**, because that is the one Sunday of the year that announces itself. In 2025 that was the 26th.

  The division of labour is in the tenancy: [[Henrik Solvang]] supplies the alarms and replaces the units when they expire, and we supply the batteries. Two alarms in the [[🏡 Flat on Lindgate Street]], one in the hall and one outside the bedroom.

  Doing it on a fixed day means it is never done at 03:00 because of the low-battery chirp, which is how I did it in 2022.

  **Alarms:** two.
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
syl-icon: 🚨
created: 2025-01-11
updated: 2025-10-26
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
