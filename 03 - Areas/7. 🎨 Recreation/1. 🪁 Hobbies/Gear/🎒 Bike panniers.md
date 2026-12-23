---
syl-icon: 🧺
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
Purchased: 2022-05-01
Cost: 54
Usage_Log:
  - date: 2025-09-27
    hours: 0.5
    text: Market after climbing. Squash, leeks, rye loaf, sardines. Close to the limit
  - date: 2025-06-14
    hours: 0.5
    text: Strawberries on top, for once, and they arrived as strawberries
  - date: 2025-05-03
    hours: 0.5
    text: First full market load of the year. Forgot the bin bag; remembered the fish
Condition: Fair
Skill_Level: Beginner
Status: Active
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Bike panniers Banner.png]]"
Linked_Hobbies: "[[🪁 Cycling]]"
Notes: |-
  A pair of waxed canvas panniers, about 18 litres a side, that hook over the rack of the [[📦 City bike]]. Bought in May 2022 for one purpose: **the Saturday market**.

  One side takes vegetables and bread. The other takes whatever is wet. From April to October they turn the ride home from Saltmarket into the most useful twenty minutes of [[🪁 Cycling]] I do.

  - Limit, learned in practice: four kilos a side before the steering goes vague.
  - Eggs go in the rucksack. This was also learned in practice.
  - The left one has a pale stain from a jar of pickled herring in 2023 and a faint memory of it in warm weather.

  In winter they hang on the wall mount under the bike and hold the pump, the lock and Jonas's spare lights, which is where the spare lights always are when he needs them elsewhere.
Maintenance_Log:
  - date: 2024-10-05
    cost: 0
    text: Lower hook replaced by Tobias while the bike was in for its autumn service. No charge
  - date: 2024-04-13
    cost: 7
    text: Tin of canvas wax, both bags reproofed on the balcony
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
  - text: Pack heavy things low and on the left, away from the chain
    completed: true
  - text: Reproof the canvas before the autumn
    completed: false
  - text: Line one of them with a bin bag for the fish
    completed: true
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-01-11
updated: 2025-09-27
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
