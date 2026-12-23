---
NextMilestone: Two novels in 2026, the first one before April
Banner: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Active Hobbies/Reading fiction Banner.png]]"
Status: Paused
Current_Focus: There is no focus. **One novel in twelve months**, and I am recording it here so that the number has somewhere to sit and embarrass me.
Hours_Before: 0
Notes: |-
  I have read fiction since I could read, mostly on the 23:10 bus home from Mum's library shift. Somewhere around 2020 it turned into systems, statistics and Stoics, and the novels became a thing I say I miss.

  The habit [[🔹 Read 20 pages]] held on 304 days this year. **All but four of those days were non-fiction.** Twenty pages of Kahneman is reading; it is not the same as being somewhere else.

  The one novel was [[📕 The Remains of the Day]], bought off the second-hand table at [[🛒 Folio Books]] in the spring and carried to Slovenia unopened. Four sittings between Ljubljana and the lake. A butler spends a lifetime waiting to be told what he is permitted to want, and I read it a month after asking for a job out loud. It ended up in the promotion file, in a manner of speaking.

  > [!note] Why this is paused and not retired
  > Because I finished it in five days once I had nothing else to finish.
Action_Items:
  - text: Read one novel, all of it, on paper
    completed: true
  - text: Buy the next one before finishing this one, so there is no gap to fall into
    completed: false
  - text: Ask Noor for three, on the understanding that I will read one
    completed: false
Related_Files: []
Log:
  - date: 2025-08-29
    hours: 2
    text: Finished it on the jetty at Bohinj, in the last of the light, and then sat there
  - date: 2025-08-27
    hours: 1.5
    text: A hundred pages in bed. He is still explaining why nothing was his decision
  - date: 2025-08-25
    hours: 1.5
    text: Before bed, the windows open, a moth in the lampshade
  - date: 2025-08-24
    hours: 2
    text: Started it by the river in Ljubljana with a coffee I let go cold
Resources:
  - "[[📕 The Remains of the Day]]"
  - "[[🛒 Folio Books]]"
  - "[[🔹 Read 20 pages]]"
sylvics-up: "[[1. Hobbies Manager]]"
sylvics-fullscreen: true
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
Recovery_Type: Passive Restorative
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
syl-icon: 📖
Dashboard_Header_Color: "#00D4FF"
tags:
  - hobby
Dashboard_Prefix: HOBBY
Dashboard_Prefix_Color: "#67e8f9"
Resources_Urls: []
created: 2025-01-19
updated: 2025-08-30
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
