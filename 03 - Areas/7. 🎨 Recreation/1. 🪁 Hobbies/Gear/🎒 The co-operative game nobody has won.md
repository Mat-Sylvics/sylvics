---
syl-icon: 🃏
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
Purchased: 2024-12-25
Cost: 0
Usage_Log:
  - date: 2025-12-05
    hours: 1.5
    text: Theo's birthday. Lost in the last round. Ninth of nine
  - date: 2025-10-03
    hours: 1.5
    text: Lost, and nobody held an inquest
  - date: 2025-05-02
    hours: 1.75
    text: Lost on the last card. Recorded by Theo as progress
  - date: 2025-04-04
    hours: 2
    text: Lost at home, which is somehow worse
  - date: 2025-01-03
    hours: 1.5
    text: First play of the year. Lost again, stayed past one
Condition: Good
Skill_Level: Beginner
Status: Active
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/The co-operative game nobody has won Banner.png]]"
Linked_Hobbies: "[[🪁 Board games]]"
Notes: |-
  A **Christmas present, 2024**: a co-operative game for two to five players, about ninety minutes, in which everybody works together against the box. The box is undefeated.

  It lives at [[Theo Lindqvist]]'s, because that is where it is played, and comes out at the end of every first-Friday evening of [[🪁 Board games]] once the competitive games have made everyone sufficiently unreasonable.

  **Nine plays in 2025, nine losses.** Theo keeps the score sheets in the lid.

  - Closest: 2 May, lost on the very last card.
  - Most deserved: 4 April, at ours, when I spent two turns optimising a route nobody needed.
  - Least minded: 3 October, the evening Marisol and Theo told us about January.

  My theory is that we lose because each of us is quietly playing a different game: Theo to win, Marisol to finish, Jonas to build something handsome, and I to be right about the plan. The game requires four people to want the same thing for ninety minutes.

  Condition is good. One card has a bend in it, from a fist.

  **The expansion**

  There is an expansion. Theo wants it. **Vetoed, three votes to one**, on the grounds that we have not finished the first one.

  The only upgrade I want is a win, and you cannot buy those.
Maintenance_Log:
  - date: 2025-04-04
    cost: 0
    text: Flattened the bent card under the heaviest cookbook overnight. It is still bent, and still mine
  - date: 2025-01-03
    cost: 0
    text: Counted the pieces back into the box and put the score sheets in the lid, in date order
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
  - text: Read the rule about the last round again; we may have been playing it too hard
    completed: true
  - text: Sleeve the cards before the pizza gets to them
    completed: false
  - text: Win
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-01-03
updated: 2025-12-05
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
