---
tags:
  - routine
  - home/maintenance
Status: Paused
Next_Due: 2026-04-04
Recurrence: 3 days
Checklist:
  - text: "Herb trough: until it runs out of the bottom"
    completed: false
  - text: Tomato pot, at the soil, not the leaves
    completed: false
  - text: Pinch out the basil
    completed: false
  - text: Empty the saucers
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
Notes: April to the end of September, Wednesday and Saturday; daily in the heat. Edith covers when we are away.
Background: |-
  Twice a week from April to the end of September, **Wednesday and Saturday**, and daily in the heat. Paused for winter on 28 September.

  The balcony of the [[🏡 Flat on Lindgate Street]] faces the yard and gets sun until about two, which the thyme likes and the mint ignores. The planters themselves are in [[🛠️ Balcony planters]].

  > [!note] Holidays
  > [[Edith Brouwer]] covers when we are away. The watering can lives by the balcony door, and the amounts are on [[Holiday instructions for Edith]]. She waters more than I do and the plants are better for it.

  ### Done log

  - **28 September 2025**: Last watering. Cut the mint back and brought the rosemary pot inside.
  - **1 September 2025**: Back from Slovenia. Everything alive; Edith had staked the tomato.
  - **10 July 2025**: Daily this week, evenings. The coriander bolted anyway.
  - **26 May 2025**: Back from Lisbon to a basil plant twice the size I left it.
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
syl-icon: 🪴
created: 2025-04-21
updated: 2025-09-28
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
