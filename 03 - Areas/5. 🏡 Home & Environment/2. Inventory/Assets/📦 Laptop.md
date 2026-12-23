---
tags:
  - asset
  - home/inventory
sylvics-up: "[[1. Asset Directory]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Purchased: 2025-10-06
Cost: 1150
Model_Number: 14-inch, 16 GB memory, 512 GB drive. Nothing clever.
Manual_Link: "[[Laptop warranty]]"
Location: Desk in the spare room; in the rucksack Tuesday to Thursday
Status: Active
Category: Electronics
Vendor: Electronics shop near Central Station
Next_Service_Date: 2026-10-06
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
  - text: Add it to the contents insurance schedule
    completed: true
  - text: Take the old machine to be wiped and recycled
    completed: false
Service_History:
  - date: 2025-10-12
    desc: Restored the last of the drafts folder from the backup drive; one week of notes lost, none of them good
    cost: 0
  - date: 2025-10-06
    desc: Bought by 13:00, set up until midnight from the Sunday backup
    cost: 0
Dashboard_Prefix: ASSET
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 💻
Notes: |-
  The old one made a noise on Sunday the 5th and **died at 10:15 on Monday 6 October**, two days before Hamburg and three before an issue was due. I did not shop around. 1,150 euros, bought the same afternoon.

  - **Paid from the buffer, not the fund.** That is what `Kittiwake buffer` is for, and it is the first time I have used it for its purpose. The sabbatical fund did not move. The month is written up in [[📊 2025-10 - Budget]].
  - Warranty is two years from the day: [[Laptop warranty]] says what it covers and what it does not.
  - Listed on [[🧾 Contents insurance]] with the receipt.
  - The newsletter survived because the drafts sync: [[📂 Slack in the System - 2025 issues]] lost nothing, and issue 48 went out from a hotel desk.

  What I learned is boring. The backup ran on Sundays, the laptop died on a Monday, and so I lost one day rather than six. *Boring works*, as Bram says about something else entirely.
created: 2025-10-06
updated: 2025-10-27
demo: true
---

```sylvics-view
EntityDashboardHero
```
