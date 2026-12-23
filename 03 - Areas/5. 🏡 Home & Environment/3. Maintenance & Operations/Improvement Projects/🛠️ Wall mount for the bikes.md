---
tags:
  - project
  - home/improvement
sylvics-up: "[[3. Home Improvements Hub]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Status: Completed
Budget: 70
Actual_Cost: 58
Room: Hallway, left of the front door
Contractor_Link: "[[Jonas Reuter]]"
Start_Date: 2023-09-16
End_Date: 2023-09-16
Action_Items:
  - text: Find the solid part of the wall. Jonas knocked on it for ten minutes
    completed: true
  - text: Mine at 110 cm, his at 175
    completed: true
  - text: Hang both and stand back
    completed: true
  - text: Stop leaning them on the radiator
    completed: true
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Improvement Projects/Wall mount for the bikes - Photo 1.jpg
Dashboard_Layout:
  - color: "#FF9F43"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 💰
    label: EXPENSES
    key: ""
    type: Expenses Log
    folder: ""
    options: []
    options2: []
    width: 66%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 33%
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
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 🗓️
    label: Log
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 📷
    label: PHOTOS
    key: Gallery
    type: gallery
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: 📌
    label: TASKS
    key: ""
    type: link_table
    hideEmpty: true
    folder: ""
    options:
      - in=02 - Planning/3. 🚀 Execution/2. 📌 Tasks
      - skip=Masterpage
      - direction=both
      - column=Task:file
      - column=Status:Task_Status
      - column=Deadline:due-date
      - sort=due-date
      - limit=20
      - empty=No task note is linked to this project yet.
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
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#FF9F43"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Header_Schema:
  - color: "#FF9F43"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Wishlist
      - Planning
      - Active
      - Paused
      - Completed
      - Cancelled
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📍
    label: Location
    key: Room
    type: location
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Started
    key: Start_Date
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏁
    label: Finished
    key: End_Date
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 👤
    label: Done By
    key: Contractor_Link
    type: folder_select
    options: []
    formula: ""
    folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/👤 Contacts, 04 - Resources/3. 🌐 Entities/2. 🏢 Companies & Organizations, 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/10. Services & Utilities
    hideZero: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#FF9F43"
Expenses_Log:
  - date: 2023-09-16
    desc: Two horizontal wall hooks with rubber sleeves
    cost: 42
  - date: 2023-09-16
    desc: Heavy plugs and coach screws
    cost: 9
  - date: 2023-09-16
    desc: Clear plastic sheet behind the wheels, so the wall stays white
    cost: 7
Dashboard_Prefix: HOME PROJECT
Dashboard_Prefix_Color: "#fdba74"
syl-icon: 🚲
Notes: |-
  **Done in an afternoon in September 2023, and kept here as a finished example.**

  Two bikes in a narrow hallway meant one of them was always leaning on the radiator. [[Jonas Reuter]] found the solid part of the wall by knocking on it for ten minutes, marked two heights and drilled.

  - The [[📦 City bike]] hangs at 110 cm and his at 175, so the handlebars miss each other.
  - A clear sheet behind the wheels keeps the wall white, more or less.
  - **58 euros against 70.**

  Two years on, nothing has moved and nobody has walked into a pedal.
created: 2025-01-11
updated: 2025-01-11
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
