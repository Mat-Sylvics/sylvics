---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-04-19
Recurrence: 6 months
Checklist:
  - text: Scrub with coarse salt, rinse, dry on the heat
    completed: false
  - text: Thinnest possible film of oil, inside, outside and handle
    completed: false
  - text: Wipe it off again as if it were a mistake
    completed: false
  - text: Upside down in the oven at 230 degrees for an hour
    completed: false
  - text: Leave to cool in the oven; second coat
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
Notes: April and October. Thin, hot, twice; open the window.
Background: |-
  Twice a year, April and October, or sooner if something acidic has taken the middle back to grey.

  For the [[📦 Cast-iron pan]]. The method is Emil's and fits on a card: *thin, hot, twice*. What makes the surface is the oil baking into a hard layer, and a thick coat only goes sticky, which I found out the first time.

  Open the kitchen window. It smokes.

  The everyday care is part of [[🪁 Cooking]] and not of this note: hot water, no soaking, dry it on the hob.

  Afterwards it goes back on its hook on the [[🛠️ Kitchen pegboard]].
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
syl-icon: 🍳
created: 2025-01-25
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
