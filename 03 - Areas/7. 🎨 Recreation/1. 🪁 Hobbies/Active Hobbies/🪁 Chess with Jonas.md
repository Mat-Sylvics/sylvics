---
NextMilestone: None. Dropped in February 2025 after eleven straight losses
Banner: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Active Hobbies/Chess with Jonas Banner.png]]"
Status: Retired
Current_Focus: "**Dropped.** We stopped in February, after he won eleven in a row and I noticed I was preparing for a game with my own partner the way I prepare for a roadmap review."
Hours_Before: 42.25
Notes: |-
  A wooden set appeared at Christmas 2023 and for a year we played most Sunday evenings at the kitchen table. I won often enough at first to believe it was close.

  It was not close. [[Jonas Reuter]] thinks in sections and sees the whole board as one drawing; I see the three squares I am worried about. By January he was winning every game, kindly, and I had started reading about openings on the tram. That was the sign. **A hobby I revise for is a second job.**

  Nothing was lost. We still sit at the same table on the first Friday of the month, on the same side for once, at [[🗓️ First-Friday board games]], and lose together. See [[🪁 Board games]].

  Kept as a record, because *retired on purpose* is a status I would like to use more often.
Action_Items:
  - text: Learn one opening properly instead of four badly
    completed: true
  - text: Stop narrating my mistakes while making them
    completed: false
  - text: Put the board back in its box and the box on the high shelf
    completed: true
Related_Files: []
Log:
  - date: 2025-02-09
    hours: 1
    text: Eleventh in a row. He apologised, which was worse. We agreed, quite cheerfully, to stop
  - date: 2025-02-02
    hours: 0.5
    text: A short one before packing for Rotterdam. Lost a rook to a fork I had read about that morning
  - date: 2025-01-26
    hours: 1.25
    text: Held out for fifty moves, then walked into the same pin as last week
  - date: 2025-01-12
    hours: 1
    text: "After the matinee. He plays as he draws: slowly, and already knowing where the wall goes"
Resources:
  - "[[Jonas Reuter]]"
  - "[[🗓️ First-Friday board games]]"
  - "[[🪁 Board games]]"
sylvics-up: "[[1. Hobbies Manager]]"
sylvics-fullscreen: true
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
Recovery_Type: Active Draining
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
syl-icon: ♟
Dashboard_Header_Color: "#00D4FF"
tags:
  - hobby
Dashboard_Prefix: HOBBY
Dashboard_Prefix_Color: "#67e8f9"
Resources_Urls: []
created: 2025-01-12
updated: 2025-02-23
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
