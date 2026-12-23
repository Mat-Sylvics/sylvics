---
syl-icon: 👟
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
Purchased: 2024-03-16
Cost: 119
Usage_Log:
  - date: 2025-12-06
    hours: 2.5
    text: The blue 6B in the cave. The right heel hook held, which it would not have on the old sole
  - date: 2025-10-25
    hours: 1.5
    text: First session on the resole, back at the wall gently after the cold. Sticky. Slightly alarming
  - date: 2025-09-20
    hours: 6
    text: Sarn Ridge. Sandstone eats rubber faster than plastic does
  - date: 2025-05-03
    hours: 1.5
    text: Slabs. A downturned shoe on a slab is an argument with physics
  - date: 2025-03-15
    hours: 1.5
    text: The yellow crimp. The shoes were not at fault
Condition: Good
Skill_Level: Intermediate
Status: Active
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Climbing shoes Banner.png]]"
Linked_Hobbies: "[[🪁 Bouldering]]"
Notes: |-
  My **second pair**, bought at [[🛒 Gritstone Outfitters]] on 16 March 2024, two years after the first. Slightly downturned, two velcro straps, half a size under my street shoes. Good on small edges, unkind on slabs, which mattered rather a lot between April and August.

  - The **left toe** wears through first. I drag it.
  - They live clipped to the outside of the bag with the [[🎒 Chalk bag]], because of the smell.
  - Resoled in October. Gritstone send theirs away and quoted three weeks, so they went to the [[🔧 Cobbler on Fennick Row]] on 11 October, who had them back on the 24th for 38 euros and did not comment on the state of them.

  The new rubber was sticky enough that the first session back felt like cheating. Six weeks later they went up the 6B. See [[🪁 Bouldering]].

  The first pair, flat and comfortable and from 2022, is in the hall cupboard and came to Sarn Ridge as the spare.

  The October resole is filed as [[Receipt - Climbing shoe resole - Oct 2025]].
Maintenance_Log:
  - date: 2025-10-24
    cost: 38
    text: Half resole and toe patch, both shoes, collected from the cobbler on Fennick Row after thirteen days
  - date: 2025-06-28
    cost: 0
    text: Scrubbed the soles with a wet brush and washed the liners. Long overdue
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
  - text: Resole before the rand goes, not after
    completed: true
  - text: Air them on the balcony rail after every session, never in the bag
    completed: true
  - text: Keep the first pair for outdoor days where rubber does not matter
    completed: false
  - text: Stop dragging the left toe on every traverse
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-01-04
updated: 2025-12-06
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
