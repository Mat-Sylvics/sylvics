---
syl-icon: 🪢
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
Purchased: 2025-04-07
Cost: 14
Usage_Log:
  - date: 2025-09-05
    hours: 1
    text: Deadlift day, the last week with straps. Took them off for the warm-up sets to see
  - date: 2025-06-27
    hours: 1
    text: Final hinge day of block two. By now I thread them without looking
  - date: 2025-05-16
    hours: 1
    text: Hinge day. Left strap twisted, noticed on the third rep
  - date: 2025-04-25
    hours: 1.25
    text: First hinge day with them. Four minutes of knot-tying per set
Condition: Good
Skill_Level: Beginner
Status: Stored
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Lifting straps Banner.png]]"
Linked_Hobbies: "[[♦️ Barbell technique]]"
Notes: |-
  Two strips of black cotton webbing with a loop at one end. **14 euros.** Bought on 7 April, the first day of block two.

  They are the workaround. With a strained pulley in the left ring finger I was not allowed to grip a heavy bar, and without gripping a bar there is no [[🏋️ Deadlift]]. The straps tie the wrist to the bar, so the back and legs could keep working while the hand did almost nothing. That was Bram's rewrite of the block, and it sat alongside the [[🦾 Finger pulley return protocol]] from April until September.

  Threading them took me a fortnight to learn: loop over the wrist, tail under the bar, roll towards you like a throttle.

  I was oddly embarrassed by them, as if they were a note from my mother. **Last used on 5 September.** Ilse discharged the finger on the 12th and on the 19th I pulled 105 kg with bare hands.

  Rolled up in the side pocket of the gym bag. I am not sentimental about them.
Maintenance_Log:
  - date: 2025-09-19
    cost: 0
    text: Washed by hand in the sink, dried on the radiator, rolled into the side pocket of the gym bag
  - date: 2025-06-28
    cost: 0
    text: Chalk brushed out of the webbing. The left one is fraying at the loop and holding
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
  - text: "Learn the threading: loop over the wrist, tail under the bar, roll towards me like a throttle"
    completed: true
  - text: Take them off for the warm-up sets as soon as Ilse allows a grip
    completed: true
  - text: Stop apologising for them to people who have not asked
    completed: true
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-04-07
updated: 2025-09-19
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
