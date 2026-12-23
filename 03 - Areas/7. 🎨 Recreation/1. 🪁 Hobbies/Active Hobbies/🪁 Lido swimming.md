---
NextMilestone: Forty lengths without stopping at the wall to think about it
Banner: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Active Hobbies/Lido swimming Banner.png]]"
Status: Paused
Current_Focus: |-
  **Breathing on both sides.** I breathe only to the right, which at the lido means I only ever see the cranes and never the trees.

  Paused since the gate was locked in September. It comes back in May, at fourteen degrees, briefly.
Hours_Before: 92
Notes: |-
  Every length of this happens at [[🏋️ Estuary Lido]]: fifty unheated metres on the north bank, open from May to September. I started in June 2023 and have never become fast. **Twenty lengths, counted badly**, and out when my hands stop working.

  It earns its place in July. During the heat wave of 8 to 13 July the flat reached 34 degrees and the [[⚕️ Heat-wave routine]] was: train early, swim, shutters closed. Then the lido began closing early because of the crowds and the swim moved to 07:00.

  - **The wish.** On 5 July I wrote down [[⭐ Swim across the estuary at the August regatta]]. Not this year. I would like to be the kind of person who does it more than I would like to do it, and I am watching that.
  - **Somebody who did swim.** [[💸 Sunniva's charity swim]] in August: I gave 25 euros and stood on dry land.
  - **Winter.** The lengths are supposed to move indoors to [[🏋️ Northbank Pool]]. They mostly do not. A ceiling is not a sky.

  Kit is one bag by the door: [[🎒 Goggles and cap]], a towel, a coin for the locker that gives it back.
Action_Items:
  - text: Replace the goggles that leak on the left
    completed: true
  - text: Swim before work on every morning of the heat wave
    completed: true
  - text: Give to Sunniva's swim
    completed: true
  - text: Try one winter session at the indoor pool before deciding I hate it
    completed: false
  - text: Find out how far the regatta crossing actually is
    completed: false
Related_Files: []
Log:
  - date: 2025-09-14
    hours: 0.75
    text: Twenty lengths in clear cold light. Nearly the end of the year here
  - date: 2025-08-29
    hours: 0.5
    text: "Not the lido: Lake Bohinj, a last swim at dusk, the water darker than the sky"
  - date: 2025-07-11
    hours: 0.75
    text: 07:00, the fourth morning running. The only cool hour of the day
  - date: 2025-07-08
    hours: 0.75
    text: First heat-wave swim before the tram. 34 degrees forecast, the water was not
  - date: 2025-06-15
    hours: 1
    text: Sunday evening in long light with the new goggles, nearly empty
  - date: 2025-05-10
    hours: 0.25
    text: First swim of the year. Fourteen degrees. Brief
Resources:
  - "[[🏋️ Estuary Lido]]"
  - "[[🏋️ Northbank Pool]]"
  - "[[⚕️ Heat-wave routine]]"
  - "[[⭐ Swim across the estuary at the August regatta]]"
  - "[[🗞️ Heat closes Estuary Lido early for a week]]"
  - "[[🎳 Northbank Sauna]]"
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
syl-icon: 🏊
Dashboard_Header_Color: "#00D4FF"
tags:
  - hobby
Dashboard_Prefix: HOBBY
Dashboard_Prefix_Color: "#67e8f9"
Resources_Urls: []
created: 2025-01-18
updated: 2025-09-14
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
