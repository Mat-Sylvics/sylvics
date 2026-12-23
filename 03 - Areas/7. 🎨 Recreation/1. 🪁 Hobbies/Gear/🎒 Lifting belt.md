---
syl-icon: 🏋️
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
Purchased: 2025-09-01
Cost: 62
Usage_Log:
  - date: 2025-11-21
    hours: 1.25
    text: Deadlift 115 kg. Jamila shouted. I undid the belt before I noticed I was smiling
  - date: 2025-11-17
    hours: 1.25
    text: Squat 85 kg. One rep, belt on the fifth hole, one left in the tank as instructed
  - date: 2025-09-19
    hours: 1
    text: "First deadlifts with a belt and without straps: 105 kg"
  - date: 2025-09-01
    hours: 1.25
    text: First day. Put it on upside down. There is, it turns out, an upside down
Condition: Good
Skill_Level: Intermediate
Status: Active
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Lifting belt Banner.png]]"
Linked_Hobbies: "[[♦️ Barbell technique]]"
Notes: |-
  A plain leather belt, 10 mm thick, the same width all the way round, single prong. 62 euros on 1 September, the first morning of block three.

  I had resisted it for two years on the grounds that it looked like something for people who shout. [[Bram Keller]] said, in pencil, in the margin of the programme: *the belt is for bracing against, not for holding you together.* Meaning: breathe into it, push out against it, and it gives the trunk a wall to lean on.

  - **Fifth hole**, high on the waist for squats, a little lower for pulls.
  - It was stiff as a plank for three weeks. I rolled it up each evening like a sleeping bag.
  - Worn for the top sets of [[🏋️ Block 3 - Squat day]] and, from October, the heavy [[🏋️ Deadlift]] singles.

  It was on for all of testing week: 85 on the Monday, 115 on the Friday. I do not think it added a kilo. I think it removed a doubt, which on the day is worth more.

  **Upgrade wishlist**

  Nothing. Bram would say a lever buckle saves ten seconds a set and I would say I have ten seconds.

  *Possibly* a hook on the hall wall, so it stops living on the bedroom door handle.
Maintenance_Log:
  - date: 2025-10-26
    cost: 0
    text: Leather balm from the shoe box, worked in with a thumb. It finally bends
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
  - text: Mark my hole with a pen so I stop counting every set
    completed: true
  - text: Belt on for the heavy triples only, never the warm-ups
    completed: true
  - text: Learn to brace without it on deload weeks
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-09-01
updated: 2025-11-21
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
