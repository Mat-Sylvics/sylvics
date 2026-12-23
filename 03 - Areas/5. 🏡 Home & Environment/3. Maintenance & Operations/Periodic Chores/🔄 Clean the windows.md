---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-04-18
Recurrence: 6 months
Checklist:
  - text: Insides, all seven (me)
    completed: false
  - text: Outsides, leaning out with the long squeegee (Jonas)
    completed: false
  - text: Frames and sills
    completed: false
  - text: Balcony door, both sides
    completed: false
  - text: Agree whose turn it was to start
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
Notes: April and October. Jonas does the outsides, I do the insides; vinegar and newspaper.
Background: |-
  Twice a year, **April and October**, argued about both times.

  [[Jonas Reuter]] does the outsides because he is taller and can reach the far corner of the bedroom window from inside. I do the insides because I am not. The argument is about when, never about who.

  - Third floor of the [[🏡 Flat on Lindgate Street]]: nothing on the street side is cleaned from outside by anyone but the rain.
  - Vinegar and newspaper. He has an architect's opinions about streaks.
  - October's round was the 19th, the day after the first weekend of draught-proofing, so the frames were clean for the strip.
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
syl-icon: 🪟
created: 2025-01-11
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
