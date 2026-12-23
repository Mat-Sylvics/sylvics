---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2021-06-20
Cost: 399
Model_Number: "7 kg front loader, 1400 spin. Ours, not the landlord's: it leaves when we do."
Manual_Link: "[[Washing machine manual and error codes]]"
Location: Bathroom, left of the door
Status: Active
Category: Appliance
Vendor: ""
Next_Service_Date: 2026-03-07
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
  - text: "Door seal is going grey at the bottom: wipe after every wash"
    completed: false
Service_History:
  - date: 2025-12-07
    desc: "Filter cleared: one sock, two hair ties, a climbing-wall wristband"
    cost: 0
  - date: 2025-09-07
    desc: Filter cleared; ran an empty hot wash
    cost: 0
  - date: 2025-06-08
    desc: Drain error mid-cycle. It was the filter. It is always the filter.
    cost: 0
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 🧺
Notes: |-
  **Ours, not the landlord's: it leaves when we do.** A 7 kg front loader, bought in June 2021 for 399 euros. It stands in the bathroom of the [[🏡 Flat on Lindgate Street]], left of the door.

  - It runs twice a week: [[🔄 Laundry]], with [[📦 Laundry liquid]].
  - Every quarter the drain filter comes out, front bottom right, behind the flap: [[🔄 Washing machine filter]]. December's haul was one sock, two hair ties and a climbing-wall wristband.
  - When it stops mid-cycle and shows a code, the answer is in [[Washing machine manual and error codes]]. **So far it has always been the filter.**
  - The door seal is going grey at the bottom. Wipe it after every wash and leave the door open.
created: 2025-01-19
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero
```
