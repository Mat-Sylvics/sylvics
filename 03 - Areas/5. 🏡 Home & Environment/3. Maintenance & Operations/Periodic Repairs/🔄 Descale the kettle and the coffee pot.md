---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-02-14
Recurrence: 2 months
Checklist:
  - text: "Kettle: citric acid, two tablespoons to a litre, boil, stand 20 minutes"
    completed: false
  - text: Rinse and boil twice with clean water
    completed: false
  - text: "Coffee pot apart: base, funnel, filter plate, gasket"
    completed: false
  - text: Soak the base and funnel in warm citric acid solution, 15 minutes
    completed: false
  - text: Check the safety valve moves; rinse everything
    completed: false
  - text: One throwaway brew before drinking any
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
Notes: Every two months. Citric acid, not vinegar, and rinse twice.
Background: |-
  Every two months. **The water in Fennick is hard**: the kettle grows a white crust at the waterline in about six weeks and the [[📦 Stovetop coffee pot]] goes slow and then spits.

  Citric acid, not vinegar. Limescale is mostly calcium carbonate and any mild acid dissolves it, but vinegar leaves the next three coffees tasting of chip shop.

  The pot is aluminium, so no dishwasher and no long soak, fifteen minutes at most. The gasket was replaced in December.

  The throwaway brew uses the end of a bag of [[📦 Coffee beans]], which is the only waste I allow in that department.

  ### Log

  - **14 December 2025**: Both done. New gasket in the pot.
  - **12 October 2025**: Both done. Second day of the cold, and I could not taste the difference anyway.
  - **10 August 2025**: Both done, and the filter plate scrubbed with a brush.
  - **15 June 2025**: Kettle only.
  - **13 April 2025**: Both done.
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
syl-icon: 🫖
created: 2025-01-26
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
