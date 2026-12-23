---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-01-03
Recurrence: 1 week
Checklist:
  - text: Vacuum every room, hall last
    completed: false
  - text: Mop the kitchen and the hall
    completed: false
  - text: Dust the shelves and the record cabinet
    completed: false
  - text: Bathroom, top to bottom (Jonas)
    completed: false
  - text: Glass and paper down to the yard
    completed: false
  - text: Wipe the skirting boards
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
Notes: Saturdays after the market. Vacuum before mop; I do floors, Jonas does the bathroom. Take the recycling down on the way.
Background: |-
  Every Saturday after the market, shared with [[Jonas Reuter]]. **I do floors, he does the bathroom.** This was negotiated in 2021 and has not been reopened.

  - The [[📦 Vacuum cleaner]] first, then the mop. Pallet watches the vacuum from the top of the wardrobe with real hatred.
  - Music is Vivaldi, loud: [[🎵 The Four Seasons]], all four of them. I am not proud of it. *Summer* gets the floors done and the last movement of *Winter* is about the right length for the hall.
  - The run to the yard is half of [[🔄 Bins and recycling]].

  It takes **55 minutes** with two of us and the whole afternoon with one. The skirting boards are on the list as an aspiration.

  ### Done log

  - **20 December 2025**: Done before Averley. Jonas did the bathroom with the window open because the heating was only just back.
  - **6 December 2025**: Skipped the mop. First 6B in the morning and no arms left.
  - **18 October 2025**: Half a clean: I had a cold and did the hall only.
  - **12 July 2025**: 34 degrees. Vacuumed at 08:00 and called that enough.
  - **24 May 2025**: Missed, Lisbon. Edith reported that the flat was acceptable.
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
syl-icon: 🧽
created: 2025-01-05
updated: 2025-12-20
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
