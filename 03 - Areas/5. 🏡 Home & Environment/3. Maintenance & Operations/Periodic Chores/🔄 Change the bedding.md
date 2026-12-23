---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-01-11
Recurrence: 2 weeks
Checklist:
  - text: Strip the bed, open the window
    completed: false
  - text: Sheets and covers on 60 degrees
    completed: false
  - text: Turn the mattress, every second time
    completed: false
  - text: Spare set on from the hall cupboard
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
Notes: Every second Sunday, as its own load. The duvets go to the laundrette in April and October, not in the machine.
Background: |-
  Every second Sunday. It is one extra load on top of [[🔄 Laundry]] and it fills the [[📦 Washing machine]] to the door.

  The duvets themselves do not fit a 7 kg drum. They go to [[🔧 Suds Laundrette]] **twice a year**, in April and October, in two blue bags on the tram.

  Pallet treats a freshly made bed as an invitation.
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
syl-icon: 🛏️
created: 2025-01-05
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
