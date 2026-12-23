---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-03-08
Recurrence: 3 months
Checklist:
  - text: Towel and the shallow baking tray on the floor first
    completed: false
  - text: Drain the little hose, then unscrew the filter
    completed: false
  - text: Clear it, rinse it, check the impeller turns
    completed: false
  - text: Empty hot wash with nothing in it
    completed: false
  - text: Wipe the door seal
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
Notes: First Sunday of March, June, September and December, straight after a load. Look up any error code in the manual before touching anything.
Background: |-
  Quarterly, on the first Sunday of March, June, September and December, straight after a load of [[🔄 Laundry]] so the drum is already empty.

  The [[📦 Washing machine]] is ours and nobody else is going to do this. In June I skipped it by a week and the machine stopped mid-cycle with a drain error and a drum full of grey water.

  December's haul: one sock, two hair ties and a wristband from the climbing wall.

  If it shows a code instead of draining, look it up in [[Washing machine manual and error codes]] before touching anything.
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
syl-icon: 🌀
created: 2025-01-19
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
