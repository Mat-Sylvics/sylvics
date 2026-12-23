---
syl-icon: 🔭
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
Purchased: 2025-07-26
Cost: 0
Usage_Log:
  - date: 2025-12-14
    hours: 1
    text: The hide at Marsh End. Cold enough that the focus wheel was stiff
  - date: 2025-09-07
    hours: 0.5
    text: Castle Mound at dusk with Jonas and a flask, pointed at the eclipsed moon and not at a bird
  - date: 2025-08-02
    hours: 1
    text: Estuary wall at seven. One wader, one unanswered question
  - date: 2025-07-26
    hours: 1
    text: First hour. Spent ten minutes of it learning which end to look through
Condition: Fair
Skill_Level: Beginner
Status: Active
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/Binoculars, 8x32 Banner.png]]"
Linked_Hobbies: "[[🪁 Birdwatching on the estuary]]"
Notes: |-
  **Not mine.** They belong to [[Edith Brouwer]], on what she calls indefinite loan, since the stairs on 26 July.

  Eight times magnification, 32 mm lenses, in a stiff leather case that smells of a wardrobe. Older than I am. Heavier than they look. The neck strap has been repaired with electrical tape by someone who knew how to wrap a cable.

  She was a ship's radio operator and when I asked what they had seen she said *mostly weather*, and then listed four ports.

  - The right eyepiece has its own focus ring. Set it once for my eyes and leave it.
  - They fog when I take them from a warm flat into a cold morning. Wait two minutes.
  - Steadier with elbows on the estuary wall, or on the shelf in [[🌳 Marsh End bird hide]].

  The cost is nought. I have no intention of working out the value. Everything they are used for is in [[🪁 Birdwatching on the estuary]].
Maintenance_Log:
  - date: 2025-08-03
    cost: 6
    text: Lens cloth and a small bottle of cleaning fluid. Sixty years of thumbprints came off the eyepieces
  - date: 2025-07-27
    cost: 0
    text: Rewrapped the strap repair with fresh tape, in the original style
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
  - text: Set the right eyepiece for my eyes once and leave it alone
    completed: true
  - text: Buy a lens cloth and clean the eyepieces properly
    completed: true
  - text: Wait two minutes for the fog to clear before deciding there are no birds
    completed: true
  - text: Ask Edith for the four ports again and write them down
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-07-26
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
