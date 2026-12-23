---
syl-icon: 👞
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
Purchased: 2023-09-10
Cost: 95
Usage_Log:
  - date: 2025-11-17
    hours: 1.25
    text: Testing week. 85 kg, one rep, heels down the whole way
  - date: 2025-09-01
    hours: 1.25
    text: First day of block three, with the new belt. Felt overdressed
  - date: 2025-06-02
    hours: 1
    text: Front squats at 60 kg. No grip needed, so the finger stayed out of it
  - date: 2025-01-06
    hours: 1.25
    text: "First squat day of the new block: 72.5 kg for fives"
Condition: Good
Skill_Level: Intermediate
Status: Active
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Lifting shoes Banner.png]]"
Linked_Hobbies: "[[♦️ Barbell technique]]"
Notes: |-
  Raised wooden heel, hard flat sole, one strap over the laces. Bought in September 2023, about nine months after I started with Bram, when he watched my heels lift in the bottom of a squat and said, mildly, that I could fix my ankles in two years or my shoes in a week.

  They are for **squats only**: [[🏋️ Back squat]] and front squats. Deadlifts are done in socks. They have been through all of [[📂 Three strength blocks]], from 72.5 kg for fives in January to the 85 in November, and they look it.

  - Laces tight, strap tighter, heel knocked back into the cup before the bar comes off the rack.
  - They are useless for walking. I tried once.
  - The strap came loose in June and went to the [[🔧 Cobbler on Fennick Row]], who restitched it while I waited and charged me less than a coffee and a bun.

  Filed under the hobby folder because the vault keeps gear here; they have never been near a climbing wall.
Maintenance_Log:
  - date: 2025-07-05
    cost: 9
    text: Strap restitched at the cobbler, done while I waited
  - date: 2025-01-05
    cost: 0
    text: Leather cleaned and the insoles aired before the block started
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
  - text: Wipe the soles before stepping on the platform; Bram notices
    completed: true
  - text: Have the loose strap stitched before it becomes a missing strap
    completed: true
  - text: Never wear them to walk to the tram again
    completed: true
  - text: New laces, the flat kind
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-01-06
updated: 2025-11-21
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
