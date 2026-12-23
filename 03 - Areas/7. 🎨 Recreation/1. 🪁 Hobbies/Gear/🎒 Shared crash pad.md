---
syl-icon: 🛏️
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
Purchased: 2025-09-14
Cost: 36
Usage_Log:
  - date: 2025-09-21
    hours: 2
    text: Second day. An hour on the low boulders in the morning before the ropes came out
  - date: 2025-09-20
    hours: 1.5
    text: First day at Sarn Ridge. Fell on it twice from knee height and was grateful both times
Condition: Good
Skill_Level: Beginner
Status: Stored
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Shared crash pad Banner.png]]"
Linked_Hobbies: "[[🪁 Bouldering]]"
Notes: |-
  **One fifth of a mattress.** Five of us from the Sarn group bought a folding foam pad between us, 180 euros in all, 36 each. I paid on 14 September and was irritable about it for an afternoon, mostly because it was the third climbing purchase in a fortnight.

  It folds in half, has two shoulder straps and a strip of carpet for wiping shoes. It is for the boulders below the main edge at [[🏞️ Sarn Ridge]], where the alternative to a pad is the ground.

  Part of the kit for [[📂 First outdoor climbing weekend at Sarn Ridge]]. [[Caleb Ostrow]] has the hallway, so it lives with him. He explained, at length and with a diagram in the dust, why ten centimetres of foam roughly triples the distance over which a falling person stops.

  I own the corner with the carpet on it. That has been agreed.
Maintenance_Log:
  - date: 2025-09-21
    cost: 0
    text: Grit brushed off the carpet strip, then stood open in Caleb's hallway to dry before it was folded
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
  - text: Pay my fifth
    completed: true
  - text: Agree who stores it, before it becomes whoever has the biggest hallway
    completed: true
  - text: Write the five names inside the flap
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-09-14
updated: 2025-09-21
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
