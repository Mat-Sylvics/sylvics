---
NextMilestone: Win the co-operative game once. Any margin. Any witnesses
Banner: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Active Hobbies/Board games Banner.png]]"
Status: Active
Current_Focus: "**Stop explaining the optimal move to the table.** It is a co-operative game and I play it like a stand-up I am chairing. Jonas builds beautiful walls in the wrong place and is happier than I am."
Hours_Before: 195
Notes: |-
  The **first Friday of the month**, nearly always at Theo and Marisol's on Harrow Hill, since January 2020. The standing arrangement is [[🗓️ First-Friday board games]]; this note is for what I am like while it happens.

  [[Theo Lindqvist]] is competitive at games and nowhere else in his life, which makes him a pleasure to lose to. Marisol Pérez plays fast and is usually right. [[Jonas Reuter]] plays for the look of the board.

  Every evening ends with [[🎒 The co-operative game nobody has won]]. We first lost it on the café's copy at [[🎳 The Meeple Room]], concluded that the café's copy was the problem, and were given our own. **Played nine times in 2025. Lost nine.**

  - Nine evenings this year: January, February, March, April, May, July, October, November, December.
  - The two-player branch of this hobby was [[🪁 Chess with Jonas]]. It did not survive February.
  - Rule of the house: pizza is ordered before any box is opened.
Action_Items:
  - text: Host once ourselves (4 April, lost at home)
    completed: true
  - text: Bring a card for Theo's birthday on 5 December
    completed: true
  - text: Let somebody else read the rules aloud
    completed: false
  - text: Ask whether January still happens, with the baby due
    completed: false
Related_Files: []
Log:
  - date: 2025-12-05
    hours: 4
    text: At Theo's, doubling as his birthday. Lost the co-operative game in the last round, ninth time of nine
  - date: 2025-10-03
    hours: 3.5
    text: Marisol and Theo are expecting in January. We lost, and for once nobody held an inquest
  - date: 2025-05-02
    hours: 3.5
    text: Lost on the very last card. Theo filed the score sheet as evidence of progress
  - date: 2025-04-04
    hours: 4
    text: At ours for once. Six people round a table built for four. Lost at home
  - date: 2025-01-03
    hours: 5
    text: At Theo's. Lost again, stayed past one, ate everything, cooked nothing
Resources:
  - "[[🗓️ First-Friday board games]]"
  - "[[🎳 The Meeple Room]]"
  - "[[Theo Lindqvist]]"
  - "[[🪁 Chess with Jonas]]"
sylvics-up: "[[1. Hobbies Manager]]"
sylvics-fullscreen: true
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
Recovery_Type: Active Restorative
Dashboard_Layout:
  - color: "#00D4FF"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 🎯
    label: CURRENT FOCUS
    key: Current_Focus
    type: textarea
    autoHeight: true
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 🚩
    label: NEXT MILESTONE
    key: NextMilestone
    type: textarea
    autoHeight: true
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
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 🗓️
    label: Log
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: ⏱️
    label: SESSIONS
    key: Log
    type: skill_logger
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    byName: true
    logDays: Log
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 📝
    label: Notes
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    autoHeight: true
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 📚
    label: RESOURCES
    key: Resources
    type: resource_grid
    fill: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 🎒
    label: GEAR
    key: ""
    type: custom_dataview
    hideEmpty: true
    folder: 2. Hobbies Gear Manager
    options:
      - TABLE WITHOUT ID file.link AS "Gear", Status, Condition, sum(Usage_Log.hours) AS "Hours" FROM "03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear" WHERE contains(string(Linked_Hobbies), this.file.name) SORT file.name ASC LIMIT 25
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00D4FF"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Header_Schema:
  - color: "#00D4FF"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Paused
      - Retired
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🔋
    label: Energy
    key: Recovery_Type
    type: select
    options:
      - Active Restorative
      - Passive Restorative
      - Active Draining
      - Passive Draining
      - Uncategorized
      - Hidden
    formula: ""
    folder: ""
    hideZero: false
  - color: "#00D4FF"
    icon: 📈
    label: Time put in
    key: Practice_Hours
    type: rpg_level
    showHours: true
    options: []
    formula: ""
    folder: ""
    hideZero: false
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Strip_Emojis: true
syl-icon: 🎲
Dashboard_Header_Color: "#00D4FF"
tags:
  - hobby
Dashboard_Prefix: HOBBY
Dashboard_Prefix_Color: "#67e8f9"
Resources_Urls: []
created: 2025-01-03
updated: 2025-12-05
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
