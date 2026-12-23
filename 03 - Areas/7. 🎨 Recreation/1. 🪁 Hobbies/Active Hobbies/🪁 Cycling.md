---
NextMilestone: Ride the full Harrow Downs loop in March, before the legs have had a summer to prepare
Banner: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Active Hobbies/Cycling Banner.png]]"
Status: Active
Current_Focus: Nothing to improve, which is the point. **Ride to work from April to October and do the Sunday loop when Jonas is not at the studio.** The one rule is that I do not time it.
Hours_Before: 773.75
Notes: |-
  The bike is the [[📦 City bike]]: steel, seven hub gears, bought second-hand in April 2018 and worth more to me than it would fetch. It came back out properly in 2021, when running hurt my knee ([[🩹 2021-04-17 - Left knee pain from running]]) and I stopped pretending I was a runner.

  **Two kinds of riding.**

  - *The commute.* Fennick to Greywater Docks, April to October, on office days. Twenty-two minutes, two fewer than the tram, and I arrive awake.
  - *The Sunday loop* with [[Jonas Reuter]]: eleven flat kilometres out along the [[🌳 Northbank cycle path]], then up into [[🏞️ Harrow Downs]] and round, **38 km** in all. He rides ahead on the climbs and waits at the top looking at a barn.

  The [[🎒 Bike panniers]] make it a vehicle and not a hobby: on summer Saturdays the market shop comes home in them.

  Repairs go to [[🔧 Spoke & Chain]], where Tobias Kranz tells me what does *not* need replacing, which is why I keep going back.

  Jonas forgets his lights. This is not a risk I have been able to engineer away.
Action_Items:
  - text: Spring service at Spoke & Chain before the first commute
    completed: true
  - text: New chain before it takes the sprocket with it
    completed: true
  - text: Buy Jonas a second set of lights for the ones he will forget
    completed: false
  - text: Replace the cracked front light bracket instead of the cable tie
    completed: false
Related_Files: []
Log:
  - date: 2025-10-11
    hours: 0.5
    text: Rode it to Spoke & Chain for a new chain and walked home. Last proper ride before the tram months
  - date: 2025-09-18
    hours: 0.75
    text: Commute in clear cold light, gloves for the first time since April
  - date: 2025-07-09
    hours: 0.75
    text: Left at 07:10 to beat the heat. The office bike shed was the coolest room in the building
  - date: 2025-05-29
    hours: 3.5
    text: Ascension Day. Long ride with Jonas along the north bank and on, with a stop for his lights, which he had forgotten in daylight
  - date: 2025-04-15
    hours: 0.75
    text: First commute of the year, freshly serviced, everything quiet that used to tick
Resources:
  - "[[📦 City bike]]"
  - "[[🔧 Spoke & Chain]]"
  - "[[🌳 Northbank cycle path]]"
  - "[[🏞️ Harrow Downs]]"
  - "[[🔄 Clean and oil the bike chain]]"
  - "[[🩹 2021-04-17 - Left knee pain from running]]"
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
syl-icon: 🚲
Dashboard_Header_Color: "#00D4FF"
tags:
  - hobby
Dashboard_Prefix: HOBBY
Dashboard_Prefix_Color: "#67e8f9"
Resources_Urls: []
created: 2025-01-11
updated: 2025-10-11
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
