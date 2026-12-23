---
syl-icon: 🥽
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
Purchased: 2025-06-15
Cost: 18
Usage_Log:
  - date: 2025-09-14
    hours: 0.75
    text: Twenty lengths, clear cold light, no leak
  - date: 2025-08-29
    hours: 0.5
    text: Lake Bohinj at dusk. Goggles, no cap; nobody to look presentable for
  - date: 2025-07-11
    hours: 0.75
    text: Fourth 07:00 swim running. The strap has left a line on my head that lasts until ten
  - date: 2025-06-15
    hours: 1
    text: New pair, first swim. I could see the bottom of the pool, which was not entirely welcome
Condition: Good
Skill_Level: Beginner
Status: Stored
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Goggles and cap Banner.png]]"
Linked_Hobbies: "[[🪁 Lido swimming]]"
Notes: |-
  Clear-lensed goggles with a split strap, and a plain navy silicone cap. **Replaced in June**: the 2023 pair had begun to leak on the left, so every other length was done with one eye shut.

  Bought at the front desk of [[🏋️ Estuary Lido]] on a Sunday evening and worn into the water ten minutes later. 18 euros for the two.

  The cap is less for speed than for getting to a desk afterwards without looking drowned.

  They live in the swimming bag by the door with a towel and a locker coin. Stored since the gate was locked in September. Everything else about this is in [[🪁 Lido swimming]].
Maintenance_Log:
  - date: 2025-09-14
    cost: 0
    text: Last rinse of the season in cold fresh water. Cap rescued from the towel and dried flat, for once
  - date: 2025-06-15
    cost: 0
    text: Strap adjusted at the poolside until it stopped pulling my hair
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
  - text: Replace the pair that leaks on the left
    completed: true
  - text: Rinse in cold fresh water and never wipe the inside of the lenses
    completed: true
  - text: Dry the cap flat with a little talc, not balled up in the towel
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-01-18
updated: 2025-09-14
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
