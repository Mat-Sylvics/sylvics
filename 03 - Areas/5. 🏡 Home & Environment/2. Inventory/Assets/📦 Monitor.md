---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2023-02-11
Cost: 229
Model_Number: Generic 27-inch, matte, one cable to the laptop
Manual_Link: "[[Monitor warranty and the dead pixel]]"
Location: Spare room, on the desk
Status: Active
Category: Electronics
Vendor: ""
Next_Service_Date: 2026-02-11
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
Warranty_Days: 1095
Active_Repairs:
  - text: "Warranty runs out on 10 February 2026: check the dead pixel before then"
    completed: false
Service_History:
  - date: 2025-06-14
    desc: Moved to the arm on the new desk; turned 20 degrees away from the window for the afternoon glare
    cost: 0
  - date: 2025-04-05
    desc: Carried from the kitchen table to the spare room, where it finally has somewhere to live
    cost: 0
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 🖥️
Notes: |-
  **A generic 27-inch screen, and the reason the kitchen table was never really an office.** Bought in February 2023 for 229 euros. Matte, one cable to the laptop, nothing to configure. It spent most of 2024 in its box in the box room and came out the week of [[🩹 2024-11-18 - Stiff neck from the sofa]], when a stack of cookbooks had been holding the laptop up.

  Until April it lived wherever I was working, which meant the kitchen. It moved into the spare room on the day the [[📦 Height-adjustable desk]] arrived, and went onto the arm when [[📂 Home office in the spare room]] was finished on 14 June.

  - Turned about 20 degrees away from the window: the afternoon light in that room is the one thing the drawing did not predict.
  - One dead pixel, which I only see on white pages.
  - **Warranty ends 10 February 2026.** Check the pixel before then.
created: 2025-01-12
updated: 2025-06-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
