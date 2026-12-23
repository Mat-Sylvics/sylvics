---
NextMilestone: Print one frame from Lisbon at the darkroom that I would hang without apologising for it
Banner: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Active Hobbies/Film photography Banner.png]]"
Status: Active
Current_Focus: |-
  **One roll a month, and finish it.** Thirty-six frames is a constraint I chose, and the point of it is that I look for longer before I press anything.

  This year's failing: I bracket out of fear. Two frames of the same crane are one frame and a lack of nerve.
Hours_Before: 401.5
Notes: |-
  Since June 2019, when the [[🎒 35 mm film camera]] came home from a flea-market table. **One roll a month**, more on trips: fourteen this year.

  I photograph things that do not move much: cranes, quay walls, mud at low tide, Pallet asleep. People only when they have stopped noticing.

  **Trips.** Three rolls from [[✈️ Lisbon and Sintra in May]], mostly tiles, laundry and the ferry. Two from [[✈️ Slovenia in late August]], mostly water.

  **At home.** [[🏛️ Estuary Light]] opens four days a year and I went on one of them with a full roll and came back with four frames I like. The best of the estuary pictures are now [[Estuary photographs for headers]], which is the first time the hobby has been of any use to anything.

  **Process.** Film goes to [[🛒 Halide]]: five working days for scans, which is the correct amount of time to forget what I took. Three or four frames a year earn a proper print at [[🎳 Silver Room community darkroom]], by the hour, under a red light, with nobody able to reach me.

  *Why film:* I spend the week with dashboards that refresh every thirty seconds. This is a thing that cannot be refreshed.
Action_Items:
  - text: Start a roll log, so that I know what was on a roll before I pay to find out
    completed: true
  - text: Clear twelve of my own scans for use as page headers, none with people in them
    completed: true
  - text: Shoot the lighthouse on one of its four open days
    completed: true
  - text: "Stop bracketing: one frame per subject for a whole roll"
    completed: false
  - text: Book two hours at the darkroom in January, when there is no light worth going out for
    completed: false
Related_Files: []
Log:
  - date: 2025-11-30
    hours: 2.5
    text: Silver Room, two prints from the August rolls. The jetty came out flat twice and right the third time
  - date: 2025-08-27
    hours: 1.5
    text: Lake Bohinj before breakfast. Half a roll of water and one of Jonas pretending not to be photographed
  - date: 2025-08-10
    hours: 1
    text: Went through the year's scans and picked the twelve estuary frames for headers
  - date: 2025-06-02
    hours: 0.5
    text: Collected the Lisbon scans from Halide. Of 108 frames, eleven are worth keeping, which is a good trip
  - date: 2025-05-21
    hours: 3
    text: Lisbon. Finished the third roll on the ferry, which is three months' ration in five days
Resources:
  - "[[🪁 Film photography]]"
  - "[[Film speeds I have tried]]"
  - "[[Metering notes for the rangefinder]]"
  - "[[Estuary photographs for headers]]"
  - "[[🛒 Halide]]"
  - "[[🎳 Silver Room community darkroom]]"
  - "[[🏛️ Estuary Light]]"
  - "[[✈️ Lisbon and Sintra in May]]"
  - "[[✈️ Slovenia in late August]]"
  - "[[📦 Film camera]]"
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
syl-icon: 📸
Dashboard_Header_Color: "#00D4FF"
tags:
  - hobby
Dashboard_Prefix: HOBBY
Dashboard_Prefix_Color: "#67e8f9"
Resources_Urls: []
created: 2025-01-04
updated: 2025-11-30
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
