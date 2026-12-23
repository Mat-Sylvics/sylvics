---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2025-03-29
Cost: 96
Model_Number: Three 100 cm boards on steel uprights and brackets, oiled pine
Manual_Link: ""
Location: Spare room, wall opposite the window
Status: Active
Category: Furniture
Vendor: Boards cut to length; fixings from the ironmonger
Next_Service_Date: ""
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
Active_Repairs: []
Service_History:
  - date: 2025-06-14
    desc: Re-levelled the top board; it had dropped 3 mm at the left under the statistics folders
    cost: 0
  - date: 2025-03-29
    desc: Fitted. Six holes, proper plugs, forty minutes including the argument about the spirit level
    cost: 0
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 📚
Notes: |-
  **Fitted with permission.** I asked [[Henrik Solvang]] on 10 March and he said yes on the 21st, with one condition: proper plugs. Up on 29 March.

  Part of [[📂 Home office in the spare room]], and the first thing in that room that was not a box.

  When we leave, the uprights come down and the six holes get filled. That is the agreement, and it is in his e-mail.
created: 2025-03-29
updated: 2025-06-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
