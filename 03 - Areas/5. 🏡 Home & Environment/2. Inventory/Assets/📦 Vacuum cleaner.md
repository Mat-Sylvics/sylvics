---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2022-03-12
Cost: 119
Model_Number: Generic bagged cylinder vacuum, 4-litre bags, hard-floor head
Manual_Link: "[[Vacuum cleaner manual and spare parts]]"
Location: Hall cupboard, behind the ironing board
Status: Active
Category: Appliance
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
Warranty_Days: 730
Active_Repairs:
  - text: Cable rewind sticks at the last metre
    completed: false
Service_History:
  - date: 2025-11-15
    desc: Motor filter rinsed; hose cleared of one of Pallet's toy mice
    cost: 0
  - date: 2025-08-16
    desc: New bag; brush strip on the floor head replaced
    cost: 7
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 🧹
Notes: |-
  **A generic bagged cylinder vacuum. It does one job, on Saturdays.** Bought in March 2022 for 119 euros.

  - Its week is [[🔄 Saturday clean]]: I do the floors, so it is effectively mine.
  - **Bags: 4 litre fleece, round collar.** The count is in [[📦 Vacuum bags]]; one lasts about ten weeks.
  - The foam pad of the motor filter gets rinsed and dried when the bag is changed, or when I remember.
  - The cable rewind sticks at the last metre. A tug fixes it. A new vacuum would also fix it, and is not going to happen.

  Lives in the hall cupboard, behind the ironing board.
created: 2025-02-01
updated: 2025-11-15
demo: true
---

```sylvics-view
EntityDashboardHero
```
