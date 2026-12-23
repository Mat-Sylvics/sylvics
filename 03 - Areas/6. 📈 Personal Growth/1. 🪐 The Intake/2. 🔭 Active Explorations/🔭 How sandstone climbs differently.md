---
sylvics-fullscreen: true
sylvics-up: "[[🔭 0. Explorations Masterpage]]"
tags:
  - exploration
Exploration_Status: ⚫ Concluded
Linked_Skill: "[[♦️ Climbing technique]]"
Action_Items:
  - text: Ask [[Caleb Ostrow]] what surprised him the first time outside
    completed: true
  - text: Read the access and conduct notes for the edge
    completed: true
  - text: Two indoor sessions on slopers and slabs only
    completed: true
  - text: Save the finger warm-up and actually do it at the crag
    completed: true
  - text: Write down what the instructor says about the rock
    completed: true
Curiosity_Log:
  - date: 2025-09-21 20:30
    text: "Pavel Dvořák on reading it: look for where the rock is darker and polished, because that is where everyone's feet have been, and look at the grain before you pull on an edge. He taps things. I am now a person who taps things."
  - date: 2025-09-20 21:15
    text: First route, a grade I would be embarrassed by indoors, and it took everything. Nothing is coloured. The holds are whatever you decide they are. My feet did more of the work than they ever have, which is the one gift of six months without crimping.
  - date: 2025-09-06 13:20
    text: "Caleb, over the flask: indoors you pull, outside you stand. On sandstone the friction is the hold, so it is about where your weight is and not about how hard you squeeze. He explained it with a diagram of forces on a napkin."
  - date: 2025-08-30 15:10
    text: "On the bus back to Ljubljana, reading about rock. The rule every source repeats: **do not climb sandstone when it is wet or just after rain.** It is weaker damp and holds break, which hurts the climber and ends the route for everyone after."
Linked_Files:
  - "[[📂 First outdoor climbing weekend at Sarn Ridge]]"
  - "[[🏞️ Sarn Ridge]]"
  - "[[♦️ Climbing technique]]"
  - "[[📱 Climbing technique|A five-minute finger warm-up]]"
Duration_Value: 3
Duration_Unit: Weeks
Start_Date: 2025-08-30
Conclusion: |-
  What sandstone asked for, at the level I climb:

  - **Feet and balance before fingers.** Rounded holds and friction reward standing up on them. This suited a hand that had not crimped since March.
  - **Patience with the weather.** Dry rock or no climbing, and nobody argues about it.
  - **Manners.** Clean shoes, a soft brush, no chipping at anything. The rock is softer than it looks and it is not ours.
  - **Reading.** No coloured tape. Half the difficulty was finding the route.

  The weekend itself is in [[📂 First outdoor climbing weekend at Sarn Ridge]] and the place in [[🏞️ Sarn Ridge]].

  **What it produced:** [[✈️ Sarn Ridge climbing weekend]], [[Climbing weekend kit list]], [[⭐ Climb at Sarn Ridge]].
Dashboard_Prefix: EXPLORATION
Header_Schema:
  - color: "#A855F7"
    icon: 🚦
    label: Status
    key: Exploration_Status
    type: select
    options:
      - 📥 Inbox
      - 🟢 Active
      - ⚫ Concluded
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎓
    label: Skill
    key: Linked_Skill
    type: folder_select
    options: []
    formula: ""
    folder: 02 - Planning/2. ♟️ Strategy/3. ♦️ Skills
    hideZero: true
Dashboard_Layout:
  - color: "#A855F7"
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
  - color: "#A855F7"
    icon: 🎯
    label: OBJECTIVE
    key: Objective
    autoHeight: true
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 66%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: ⏳
    label: TIME BOX
    key: ""
    type: duration_stats
    folder: ""
    options: []
    options2: []
    width: 33%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    noStretch: true
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 🗒️
    label: CURIOSITY LOG
    key: Curiosity_Log
    noStretch: true
    type: curiosity_log
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 🏁
    label: CONCLUSION
    key: Conclusion
    autoHeight: true
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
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
  - color: "#A855F7"
    icon: 📚
    label: SOURCES AND NOTES
    key: Linked_Files
    type: complementary_links
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 💎
    label: WHAT IT PRODUCED
    key: ""
    type: knowledge_yield
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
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
cssclasses:
  - dashboard
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#A855F7"
Objective: In three weeks I climb on real rock for the first time, on a finger that has been in rehabilitation since March. **I want to know what sandstone asks for that plastic does not**, so that the weekend is about the rock and not about my hand.
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🧗
created: 2025-08-30
updated: 2025-09-22
demo: true
---

```sylvics-view
EntityDashboardHero
```
