---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2019-01-01
Cost: 28
Model_Number: "Six-cup aluminium stovetop pot. Six cups is a lie: it makes two of mine."
Manual_Link: ""
Location: Kitchen, back left ring of the hob, permanently
Status: Active
Category: Tool
Vendor: ""
Next_Service_Date: 2026-02-14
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
  - text: "Handle is loose again: tighten the screw"
    completed: false
Service_History:
  - date: 2025-12-14
    desc: Descaled; new rubber gasket
    cost: 4
  - date: 2025-10-12
    desc: Descaled
    cost: 0
  - date: 2025-08-10
    desc: Descaled; scrubbed the filter plate
    cost: 0
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: ☕
Notes: |-
  **The six-cup one, which makes two of mine.** Aluminium, bought in 2019 for 28 euros, and it has not left the back left ring of the hob since.

  - **Two cups a day**, both before 14:00. The rule and the reason are in [[💊 Coffee, counted]].
  - It takes [[📦 Coffee beans]] ground a little coarser than the bag suggests.
  - The water in Fennick is hard, so every two months it gets [[🔄 Descale the kettle and the coffee pot]]. The gasket was new in December.

  Never soap. The handle screw works loose about twice a year and I tighten it about once.
created: 2025-01-26
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
