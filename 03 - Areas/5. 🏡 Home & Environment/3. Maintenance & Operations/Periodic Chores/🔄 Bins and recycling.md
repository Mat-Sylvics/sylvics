---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-01-01
Recurrence: Mon, Thu
Checklist:
  - text: Kitchen bin down to the yard the evening before
    completed: false
  - text: Paper and card, flattened
    completed: false
  - text: Food caddy emptied and rinsed
    completed: false
  - text: Glass in the blue bag for Saturday
    completed: false
cssclasses:
  - dashboard
sylvics-fullscreen: true
sylvics-up: "[[1. Chore Masterpage]]"
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#fdba74"
Header_Schema:
  - color: "#fdba74"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Paused
    formula: ""
    folder: ""
    hideZero: false
Notes: "Collected Tuesday and Friday mornings, so bags go down the night before: every three days, four after a Friday. Glass goes to the bottle bank on Saturday."
Background: |-
  Collection from the yard on **Tuesday and Friday** mornings, early. Bags go down the night before, three floors, no lift.

  Glass is not collected. It goes to the bottle bank on Saturday on the way to the market, and the rest of the recycling goes down during the [[🔄 Saturday clean]].

  The yard bins are shared by all eight flats of the [[🏡 Flat on Lindgate Street|building]]. Lena Koch next door labels hers. I have started to see why.

  ### Done log

  - **19 December 2025**: Both bags down Thursday night. Glass waiting by the door.
  - **9 December 2025**: Missed Tuesday: home from the final at 21:40 and did not think of it.
  - **11 November 2025**: Took Edith's down with ours. She is not to carry anything on those stairs for now.
Dashboard_Layout:
  - color: "#fdba74"
    icon: ☑️
    label: STEPS
    key: ""
    type: Routine Engine
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 📝
    label: NOTES
    key: Background
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 🧰
    label: EQUIPMENT AND SUPPLIES
    key: ""
    type: link_table
    folder: ""
    options:
      - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Assets
      - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Consumables
      - direction=both
      - column=Item:file
      - column=In:folder
      - column=Status:Status
      - sort=folder
      - limit=12
      - empty=No owned item or supply is linked yet.
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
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
Inherit_Blueprint: ""
Dashboard_Prefix: CHORE
Dashboard_Prefix_Color: "#fed7aa"
syl-icon: ♻️
created: 2025-01-05
updated: 2025-12-19
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
