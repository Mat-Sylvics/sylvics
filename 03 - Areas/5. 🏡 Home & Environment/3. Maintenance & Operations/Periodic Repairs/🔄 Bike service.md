---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-04-11
Recurrence: 6 months
Checklist:
  - text: Book a Saturday morning slot, drop it off before climbing
    completed: false
  - text: Brake pads and cables
    completed: false
  - text: Gears indexed
    completed: false
  - text: Wheels trued, spokes checked
    completed: false
  - text: Ask what does not need doing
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
Notes: Spring and autumn at Spoke & Chain, the spring one before the commuting months. The monthly chain clean is mine, not theirs.
Background: |-
  Spring and autumn at [[🔧 Spoke & Chain]], for the [[📦 City bike]].

  - **12 April:** the spring service before the commuting months. 85 euros.
  - **11 October:** not a full service, a new chain, 74 euros. Tobias Kranz measured the old one, showed me the gauge and said the sprocket could stay.

  That is 159 euros in a year on an eight-year-old bike that cost 320 second-hand, which is where [[❓ Replace the bike or keep repairing it]] comes from. Tobias says repair. He would earn more from the other answer, so I believe him.

  The monthly part I do myself: [[🔄 Clean and oil the bike chain]].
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
syl-icon: 🚲
created: 2025-04-12
updated: 2025-10-11
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
