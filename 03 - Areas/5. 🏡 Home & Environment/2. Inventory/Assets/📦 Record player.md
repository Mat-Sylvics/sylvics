---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2020-12-25
Cost: 260
Model_Number: Belt-drive turntable with a separate amplifier and two bookshelf speakers. Jonas's, mostly.
Manual_Link: ""
Location: Living room, on the low cabinet
Status: Active
Category: Electronics
Vendor: ""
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
Warranty_Days: 730
Active_Repairs:
  - text: Left speaker crackles below a certain volume; check the cable first
    completed: false
Service_History:
  - date: 2025-11-23
    desc: New stylus, fitted by Jonas with a torch in his mouth
    cost: 38
  - date: 2023-03-04
    desc: New drive belt
    cost: 12
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 🎶
Notes: |-
  **[[Jonas Reuter|Jonas]]'s, mostly.** A belt-drive turntable, a separate amplifier and two bookshelf speakers, in the flat since Christmas 2020. I am allowed to use it and I am not allowed to move it.

  - The record that is on it most is his copy of [[🎵 The Köln Concert]].
  - New stylus in November, fitted by Jonas with a torch in his mouth. New belt in 2023.
  - The left speaker crackles below a certain volume. It is probably the cable.
  - It is on the [[🧾 Contents insurance]] schedule at 260 euros, speakers included.
created: 2025-01-25
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
