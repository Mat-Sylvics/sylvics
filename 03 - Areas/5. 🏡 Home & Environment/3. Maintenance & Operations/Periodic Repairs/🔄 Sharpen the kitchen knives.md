---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-05-03
Recurrence: 6 months
Checklist:
  - text: Soak the whetstone ten minutes
    completed: false
  - text: "Chef's knife: coarse side, about 15 degrees, same number of strokes each side"
    completed: false
  - text: Fine side, lighter, until the burr is gone
    completed: false
  - text: Same for the small knife
    completed: false
  - text: Paper test, then a tomato
    completed: false
  - text: "Bread knife: leave it alone"
    completed: false
cssclasses:
  - dashboard
sylvics-fullscreen: true
sylvics-up: "[[2. Repair Hub]]"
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
Notes: May and November, a Sunday afternoon on the whetstone. Start with the spine on two stacked coins to find the angle.
Background: |-
  A whetstone **twice a year**, May and November, a Sunday afternoon with the radio on. Two knives that matter and one that is serrated and not my problem.

  Once a year [[Emil Reuter]] takes them to the restaurant and returns them without comment. The lack of comment is the comment. They come back able to go through a tomato under their own weight, and stay that way for about two months.

  I hold the angle by resting the spine on two stacked coins at the start and then trying to remember what that felt like. It is the part of [[🪁 Cooking]] where I am most obviously an amateur.

  A sharp knife is the main thing in [[📱 Kitchen skills|Dicing an onion without tears or drama]] as well. Emil has seen that video and says the grip is wrong.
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
Dashboard_Prefix: REPAIR
Dashboard_Prefix_Color: "#fed7aa"
syl-icon: 🔪
created: 2025-02-02
updated: 2025-11-02
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
