---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2019-06-01
Cost: 180
Model_Number: "Second-hand 35 mm rangefinder, fixed 40 mm lens. Value for insurance: 180."
Manual_Link: ""
Location: Bookshelf in the living room, in its case
Status: Active
Category: Electronics
Vendor: ""
Next_Service_Date: 2026-06-01
Dashboard_Layout:
  - color: "#FF9F43"
    icon: 📦
    label: ASSET RECORD
    key: ""
    type: Asset Tracker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 🧰
    label: UPKEEP AND SUPPLIES
    key: ""
    type: link_table
    folder: ""
    options:
      - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Consumables
      - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Periodic Chores
      - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Periodic Repairs
      - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Improvement Projects
      - direction=both
      - column=Note:file
      - column=In:folder
      - column=Next due:Next_Due
      - column=Status:Status
      - sort=folder
      - limit=20
      - empty=No routine or supply is linked to this item yet.
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: 
      - notin=Vendor,Manual_Link
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
Header_Schema:
  - color: "#FF9F43"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - In Storage
      - Broken
      - Retired
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Category
    key: Category
    type: select
    options:
      - Electronics
      - Furniture
      - Appliance
      - Vehicle
      - Tool
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📍
    label: Location
    key: Location
    type: location
    options: []
    formula: ""
    folder: ""
    hideZero: false
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#FF9F43"
Warranty_Days: 0
Active_Repairs:
  - text: Photograph it and the serial plate for the insurance file
    completed: true
Service_History:
  - date: 2025-09-06
    desc: New battery for the light meter after Slovenia
    cost: 4
  - date: 2022-06-11
    desc: Light seals replaced; shutter speeds checked
    cost: 55
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 📷
Notes: |-
  **Listed here for the insurance, not for the photography.** A second-hand 35 mm rangefinder with a fixed 40 mm lens, bought in June 2019 for 180 euros, which is also the value on the [[🧾 Contents insurance]] schedule.

  How it handles is in [[🎒 35 mm film camera]]; what I do with it is [[🪁 Film photography]], a roll a month and more on trips. This note only holds what an insurer would ask: what it is, what it cost, where it lives and when it was last opened up.

  - Lives in its case on the living-room bookshelf, never in a coat pocket.
  - Photographed, with the serial plate, for the insurance file.
  - The light meter wanted a new battery in September, after Slovenia.
created: 2025-01-18
updated: 2025-09-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
