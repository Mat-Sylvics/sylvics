---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2018-04-14
Cost: 320
Model_Number: Steel-framed city bike, seven hub gears, mudguards, rack. About eight years old.
Manual_Link: "[[City bike owner's notes]]"
Location: Hallway, on the wall mount
Status: Active
Category: Vehicle
Vendor: Bought second-hand, privately
Next_Service_Date: 2026-04-11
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
  - text: Front light bracket is cracked; cable tie for now
    completed: false
  - text: New chain
    completed: true
Service_History:
  - date: 2025-10-11
    desc: New chain at Spoke & Chain; Tobias Kranz left the sprocket alone
    cost: 74
  - date: 2025-04-12
    desc: "Spring service: brake pads, cables, gears indexed, rear wheel trued"
    cost: 85
  - date: 2024-10-05
    desc: Autumn service and a new rear tyre
    cost: 68
  - date: 2024-04-13
    desc: Spring service
    cost: 60
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 🚲
Notes: |-
  **Eight years old and still the fastest way across Fennick.** Bought second-hand in April 2018 for 320 euros: steel, seven hub gears, heavier than it looks.

  - It goes to [[🔧 Spoke & Chain]] twice a year, spring and autumn: [[🔄 Bike service]]. Tobias Kranz tells me what does not need replacing, which is most of it.
  - Between services the only thing it asks for is [[🔄 Clean and oil the bike chain]], monthly in the riding months.
  - It hangs in the hallway on [[🛠️ Wall mount for the bikes]], below Jonas's.
  - What it is for: the commute in summer and the Sunday loops. That is [[🪁 Cycling]].

  The two services of 2025 came to **159 euros**, which is the number behind [[❓ Replace the bike or keep repairing it]]. So far the answer is to keep repairing it.
created: 2025-01-11
updated: 2025-10-11
demo: true
---

```sylvics-view
EntityDashboardHero
```
