---
syl-icon: 🧗
tags:
  - gear
  - recreation
sylvics-up: "[[2. Hobbies Gear Manager]]"
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
sylvics-fullscreen: true
Purchased: 2025-09-13
Cost: 22
Usage_Log:
  - date: 2025-12-06
    hours: 2.5
    text: Chalked up four times before the 6B, three of them nerves
  - date: 2025-09-21
    hours: 4
    text: Second day at Sarn Ridge. Sandstone dust in the lining already
  - date: 2025-09-20
    hours: 6
    text: First day on rock. Dropped it once from the second bolt; it was returned to me with commentary
  - date: 2025-09-13
    hours: 2
    text: Bought before the session and used in it. The buckets looked on
Condition: Mint
Skill_Level: Beginner
Status: Active
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Chalk bag Banner.png]]"
Linked_Hobbies: "[[🪁 Bouldering]]"
Notes: |-
  Plain grey, a waist belt, a fleece lining and a drawcord. **The cheapest one on the wall** at the front desk, 22 euros.

  Indoors I had always used the communal buckets, so three and a half years in I did not own one. Outdoors there are no buckets. It was the second half of [[📌 Borrow a helmet and buy a chalk bag]], for [[📂 First outdoor climbing weekend at Sarn Ridge]]; Caleb supplied the helmet, in a carrier bag.

  Holds about a third of a block of [[📦 Climbing chalk]], crumbled. Now comes to every Saturday of [[🪁 Bouldering]], mostly so that I look like someone who has been outside.
Maintenance_Log:
  - date: 2025-09-22
    cost: 0
    text: Turned inside out over the balcony rail and the sandstone brushed out of the fleece
  - date: 2025-09-13
    cost: 0
    text: Drawcord knotted shorter, so it stops emptying itself into the rucksack
Header_Schema:
  - color: "#00D4FF"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Stored
      - Sold
      - Broken
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Condition
    key: Condition
    type: select
    options:
      - Mint
      - Good
      - Fair
      - Needs Repair
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 💰
    label: Cost
    key: Cost
    type: currency
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Purchased
    key: Purchased
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🪁
    label: Hobby
    key: Linked_Hobbies
    type: folder_select
    options: []
    formula: ""
    folder: 03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Active Hobbies
    hideZero: true
Dashboard_Layout:
  - color: "#00D4FF"
    icon: ⏱️
    label: Usage
    key: Usage_Log
    type: skill_logger
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 🛠️
    label: MAINTENANCE
    key: Maintenance_Log
    type: maintenance_log
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    autoHeight: true
    noStretch: true
    fill: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    hideEmpty: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Strip_Emojis: true
Dashboard_Header_Color: "#00D4FF"
Action_Items:
  - text: Tie the drawcord shorter so it stops emptying itself into the rucksack
    completed: true
  - text: Put a brush in the loop
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-09-13
updated: 2025-12-06
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
