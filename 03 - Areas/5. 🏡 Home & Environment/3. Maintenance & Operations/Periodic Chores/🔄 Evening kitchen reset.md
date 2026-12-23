---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2025-12-31
Recurrence: 1 day
Checklist:
  - text: Wash up or load, nothing left to soak
    completed: false
  - text: Wipe the hob and the worktop
    completed: false
  - text: Table cleared for the morning
    completed: false
  - text: Coffee pot filled for tomorrow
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
Notes: Every evening, ten minutes after dinner. Whoever did not cook washes up; leave the table clear for the morning.
Background: |-
  Ten minutes after dinner. The point is the table: I write 300 words there before seven and I will not do it next to last night's pan.

  On the nights I [[🔹 Cook dinner at home]] Jonas washes up, and the other way round on Sundays. It sits just after [[🔹 Evening shutdown]] in my head: one closes the work, the other closes the day.

  Goes through a bottle of [[📦 Washing-up liquid]] about every five weeks.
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
syl-icon: 🍽️
created: 2025-01-05
updated: 2025-12-19
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
