---
syl-icon: 📷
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
Purchased: 2019-06-01
Cost: 180
Usage_Log:
  - date: 2025-11-30
    hours: 0.5
    text: Finished the roll in the yard outside the darkroom, four frames of a wet wall
  - date: 2025-08-27
    hours: 1.5
    text: Bohinj at seven. The meter and I disagreed about water and I was right
  - date: 2025-05-21
    hours: 3
    text: Lisbon, third roll done on the ferry. The shutter is quieter than the gulls
  - date: 2025-01-19
    hours: 0.5
    text: Six frames of frost on the quay railings on the way to a brunch
Condition: Good
Skill_Level: Intermediate
Status: Active
cover: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear/35 mm film camera Banner.png]]"
Linked_Hobbies: "[[🪁 Film photography]]"
Notes: |-
  A second-hand **35 mm rangefinder with a fixed 40 mm lens**, from a table at [[🎳 Tannery Flea Market]] in June 2019. The man selling it showed me that the shutter fired and that was the whole of the warranty. 180 euros, which felt like a lot for something with a dent in the top plate.

  It is small, nearly silent, and has no zoom, so composing is done with the feet.

  - **Focus:** line up the two ghost images in the centre patch. Hard at dusk, impossible on Pallet.
  - **Meter:** a needle in the viewfinder that reads a little bright. My corrections are in [[Metering notes for the rangefinder]].
  - **Film:** what I load and what it did in estuary light is in [[Film speeds I have tried]].
  - **Developing:** [[🛒 Halide]], five working days.

  It went to [[✈️ Lisbon and Sintra in May]] in a sock inside my hand luggage and came back with three rolls. It is the tool for the whole of [[🪁 Film photography]]; there is no second body and no other lens.

  For the insurance version of this object, with its value and where it is kept, see [[📦 Film camera]].

  **Upgrade wishlist**

  **Nothing, on purpose.** The constraint is the instrument.

  If pressed:

  - A proper strap, since the current one is a bootlace.
  - A lens hood, for the afternoons when the estuary throws light back up.
  - *Not* a second camera. I have rebuilt enough systems.
Maintenance_Log:
  - date: 2025-09-06
    cost: 4
    text: New battery for the light meter after Slovenia
  - date: 2022-06-11
    cost: 55
    text: Light seals replaced and shutter speeds checked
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
  - text: New battery for the light meter before it lies to me again
    completed: true
  - text: Photograph it and the serial plate for the insurance file
    completed: true
  - text: Write down the metering habits while I still remember why
    completed: true
  - text: Have the shutter speeds checked in 2026; the slow ones sound slow
    completed: false
Dashboard_Prefix: GEAR
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-01-04
updated: 2025-11-30
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
