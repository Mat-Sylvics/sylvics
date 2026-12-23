---
syl-icon: 🔩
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
Purchased: 2025-04-02
Cost: 38
Usage_Log:
  - date: 2025-09-12
    hours: 0.2
    text: Last set, on the morning Ilse discharged me. Put the plates back in size order, which I never did before
  - date: 2025-08-15
    hours: 0.2
    text: 14 kg, held clean, nothing the day after
  - date: 2025-04-25
    hours: 0.2
    text: 6 kg after physio. Six kilograms is a bag of cat litter and it felt like a personal best
  - date: 2025-04-02
    hours: 0.2
    text: 2 kg. I have lifted heavier mugs
Condition: Good
Skill_Level: Beginner
Status: Stored
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Loading pin and plates Banner.png]]"
Linked_Hobbies: "[[🪁 Bouldering]]"
Notes: |-
  A steel loading pin, a handful of small plates, and a **20 mm wooden edge** on a short strap. 38 euros for what is essentially a stick, bought on the way home on 2 April.

  It stands on the floor with plates on it. I pick it up with four fingers of the left hand, **open-handed**, hold, and put it down. That is the entire exercise, and it is [[🏋️ No-hang finger curls]]: loading the pulley without hanging my bodyweight off it. Ten minutes a day inside [[🏋️ Finger rehabilitation, ten minutes]], under the [[🦾 Finger pulley return protocol]].

  | When | Load |
  |---|---|
  | 2 April | 2 kg |
  | 25 April | 6 kg |
  | Early summer | 8 kg |
  | August | **14 kg** |

  It lived beside the sofa from April to September, where Pallet treated it as furniture. Stored since the discharge on 12 September, in the cupboard with the first pair of shoes.

  The most boring object I own and the reason I am back at [[🪁 Bouldering]] at all.
Maintenance_Log:
  - date: 2025-09-12
    cost: 0
    text: Pin wiped down and put in the cupboard, plates in size order
  - date: 2025-06-27
    cost: 0
    text: Sanded the wooden edge lightly. Three months of one hand had polished it smooth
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
  - text: Start at 2 kg and add nothing without Ilse saying so
    completed: true
  - text: Log the load after every physio visit
    completed: true
  - text: Stop at the first sharp feeling, every time, including the days it is inconvenient
    completed: true
  - text: Keep it. Do not sell it. Hope not to need it
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-04-02
updated: 2025-09-12
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
