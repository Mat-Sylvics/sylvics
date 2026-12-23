---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-01-02
Recurrence: 1 week
Checklist:
  - text: Everything out of the vegetable drawer
    completed: false
  - text: "Anything with a date: decide"
    completed: false
  - text: Wipe the shelves
    completed: false
  - text: Write the list for Saturday from what is missing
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
Notes: Fridays before the market. Write the Saturday list from what is missing.
Background: |-
  **Fridays, before the market.** Ten minutes, and it writes the shopping list for me.

  Whatever is soft but sound becomes [[🥘 Saturday market soup]] the next day, with whatever the market adds. Half a leek and a tired carrot have fed us more often than I would admit to Emil.

  It also keeps [[🔹 Cook dinner at home]] honest: on Monday I know what is in there, because I looked at all of it on Friday.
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
syl-icon: 🥬
created: 2025-01-10
updated: 2025-12-19
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
