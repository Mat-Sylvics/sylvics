---
sylvics-fullscreen: true
sylvics-up: "[[🔭 0. Explorations Masterpage]]"
tags:
  - exploration
Exploration_Status: 📥 Inbox
Linked_Skill: "[[♦️ Systems thinking]]"
Action_Items:
  - text: Watch the first two sessions of the course and do the bathtub exercises by hand
    completed: true
  - text: Draw the backlog as one stock with an inflow (new exceptions) and an outflow (triaged)
    completed: true
  - text: Add the delay between a dispatcher flagging and engineering fixing
    completed: true
  - text: Simulate four weeks in a spreadsheet, one row per day
    completed: false
  - text: Compare the simulated curve with the real list length from the pilot
    completed: false
  - text: Decide whether this is an issue of the newsletter or just a drawing
    completed: false
Curiosity_Log:
  - date: 2025-03-08 16:20
    text: Third sitting, and the last for now. I have a drawing with two flows and one delay, and a spreadsheet that oscillates in a way the real backlog does not. Either my delay is wrong or reality has a damper I have not drawn. Launch is on Tuesday. This goes back in the drawer until the evenings come back.
  - date: 2025-02-22 10:05
    text: "Came back to it after the worst fortnight of the quarter. The slip was a stock-and-flow problem in plain sight: exceptions arrived faster than anyone could clear them and I kept reporting the level instead of the two rates. Would a model have shown me a week earlier? Honest answer: only if I had been looking at it, and I was not looking at anything."
  - date: 2025-02-08 15:40
    text: "Started the course after the pegboard went up. The first exercise is a bathtub, of course. Question I cannot answer yet: when is a drawing enough and when do you need the arithmetic? Meadows mostly draws. The course mostly computes."
Linked_Files:
  - "[[00. Introduction to System Dynamics Hub]]"
  - "[[📕 Thinking in Systems]]"
  - "[[🧩 Stocks and flows]]"
  - "[[♦️ Systems thinking]]"
  - "[[📖 Meadows on stocks, flows and delays]]"
Duration_Value: 6
Duration_Unit: Weeks
Start_Date: 2025-02-08
Conclusion: |-
  Paused in March, not concluded. The launch ate the evenings and the course needs evenings.

  What I keep from six weeks and three sittings:

  - the habit of asking for **the two rates** before the level, which went straight into [[💎 A backlog is a stock and only the outflow shrinks it]]
  - one drawing, pinned above the desk
  - a spreadsheet that is wrong in an interesting way

  The status says inbox because that is the truthful place for it. If I reopen it, I start from the simulation and not from lecture one.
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
Objective: |-
  [[📕 Thinking in Systems]] gave me the words: stock, flow, delay. **I want to know whether I can turn the words into a model**, with the Exceptions Inbox backlog as the stock, and whether a model would have told me anything my spreadsheet did not.

  The vehicle is [[00. Introduction to System Dynamics Hub]], an evening at a time.
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🛁
created: 2025-02-08
updated: 2025-03-16
demo: true
---

```sylvics-view
EntityDashboardHero
```
