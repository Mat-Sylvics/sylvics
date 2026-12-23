---
NextMilestone: None. Tried for four weeks in March 2025 and stopped
Banner: "[[99 - Meta/4. Attachments/2. My Files/03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Active Hobbies/Sketching Banner.png]]"
Status: Retired
Current_Focus: |-
  *Was:* draw the spare room well enough to decide where the desk goes, without asking Jonas.

  **Result:** I asked Jonas.
Hours_Before: 0
Notes: |-
  Four weeks in March, while [[📂 Home office in the spare room]] was still a room full of boxes and a plan.

  [[Jonas Reuter]] had drawn the room **to scale, obviously**, with the door swing and the radiator, on tracing paper at the kitchen table. I thought I would understand the room better if I drew it too. What I understood better was Jonas.

  Three hours in total. The second half of the month coincided with the finger and with having no Saturdays, and I notice that I drew most when I could not climb. It was a substitute, and not a good one.

  It joins the taster evening at [[🎳 Kiln & Co]], which produced one lopsided bowl, under *things I tried with my hands and am content to admire in others*. The bowl holds the spare keys. The sketches are in the back of the project folder and may stay there.

  > [!note] For the record
  > **Verdict: dropped, no regrets.** It ended on 6 April, the day after the desk came up the stairs and made the question academic.
Action_Items:
  - text: Buy nothing. Use the soft pencil from the drawer and the back of the plan
    completed: true
  - text: Draw the room once from the doorway
    completed: true
  - text: Draw one object a week for a month
    completed: false
  - text: Decide by 6 April whether this is a hobby
    completed: true
Related_Files: []
Log:
  - date: 2025-03-30
    hours: 0.5
    text: The desk under the window, from memory. The window came out wider than the wall it is in
  - date: 2025-03-22
    hours: 0.75
    text: A Saturday with no climbing in it. Drew my own taped hand. It looks like a glove full of sand
  - date: 2025-03-16
    hours: 0.5
    text: The radiator. It leans. The real one does not
  - date: 2025-03-09
    hours: 1.25
    text: Tried sketching the spare room from Jonas's plan. Perspective is a set of promises I cannot keep
Resources:
  - "[[📂 Home office in the spare room]]"
  - "[[Jonas Reuter]]"
  - "[[🎳 Kiln & Co]]"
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
syl-icon: 📐
Dashboard_Header_Color: "#00D4FF"
tags:
  - hobby
Dashboard_Prefix: HOBBY
Dashboard_Prefix_Color: "#67e8f9"
Resources_Urls: []
created: 2025-03-09
updated: 2025-04-06
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
