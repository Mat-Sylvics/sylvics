---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2025-04-05
Cost: 240
Model_Number: Second-hand electric sit-stand frame, 120 x 70 cm top, single motor
Manual_Link: ""
Location: Spare room, under the window
Status: Active
Category: Furniture
Vendor: The Reuse Depot, Greywater Docks
Next_Service_Date: 2026-04-05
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
  - text: Felt pads under the feet, the floorboards are marking
    completed: false
  - text: Reset the height memory after the August power cut
    completed: true
Service_History:
  - date: 2025-08-30
    desc: Tightened the crossbar bolts; the wobble at standing height is gone
    cost: 0
  - date: 2025-05-31
    desc: Cable tray fitted underneath, the 120 cm one, at the second attempt
    cost: 0
  - date: 2025-04-05
    desc: Collected, carried up three floors in two pieces, reassembled before lunch
    cost: 0
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 🪑
Notes: |-
  Second-hand from [[🛒 The Reuse Depot]], **240 euros**, collected on 5 April in Farid Mansour's car. Theo helped carry it up, which is the kind of thing a structural engineer says he enjoys. The receipt is filed as [[Receipt - Desk - Apr 2025]].

  It is the centre of [[📂 Home office in the spare room]] and the biggest line in [[🛠️ Home office in the spare room]]. The two tasks that belong to it:

  - [[📌 Buy the desk]], done on the day
  - [[📌 Order the cable tray]], which was not

  No warranty, because it is second-hand. The motor is slow and makes a noise like a tram pulling away. I stand for the first hour on Mondays and Fridays and sit for the rest, see [[⚕️ Desk breaks on home days]].

  > [!note] Ownership
  > Pallet has decided the desk is hers. I work around the edge.
created: 2025-04-05
updated: 2025-08-30
demo: true
---

```sylvics-view
EntityDashboardHero
```
