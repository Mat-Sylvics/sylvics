---
sylvics-fullscreen: true
sylvics-up: "[[🔭 0. Explorations Masterpage]]"
tags:
  - exploration
Exploration_Status: 🟢 Active
Linked_Skill: "[[♦️ Systems thinking]]"
Action_Items:
  - text: Write the three questions
    completed: true
  - text: Ask [[Bao Nguyen]] which of them our data could answer at all
    completed: false
  - text: Find one plain introduction to queueing, a chapter and not a textbook
    completed: false
  - text: Check [[📐 Little's law]] against one week of real numbers
    completed: false
Curiosity_Log:
  - date: 2025-11-09 16:10
    text: Question three. If a carrier's score in [[📂 Carrier Scorecards discovery]] depends on how fast its exceptions are resolved, and resolution time depends on how long the queue was that day, **are we scoring the carrier or the queue?**
  - date: 2025-11-09 16:00
    text: Question two. Why does a team that is busy ninety percent of the time have waits that feel far worse than a team that is busy seventy percent of the time? I have been told the relationship is not a straight line. I want to see the curve and understand why.
  - date: 2025-11-09 15:50
    text: Question one. Is the [[🧩 Bottleneck]] in support the number of people, or the variation in how long a ticket takes? Goldratt would send me to look for the pile. Where is the pile?
Linked_Files:
  - "[[📂 Carrier Scorecards discovery]]"
  - "[[🧩 Bottleneck]]"
  - "[[📐 Little's law]]"
  - "[[💎 A bottleneck sets the pace for everything upstream of it]]"
Duration_Value: 3
Duration_Unit: Months
Start_Date: 2025-11-09
Conclusion: |-
  **Too early for a conclusion: one afternoon, three questions, no reading done.** What I can extract already is the reframing itself.

  - An exception list and a support inbox are queues, so the things worth knowing are arrival rate, service time and how much both vary, not the length of the list on a Monday.
  - Question three is the one with teeth for work. If the answer is *the queue*, part of the scoring in [[📂 Carrier Scorecards discovery]] needs a correction before anyone trusts it.
  - [[📐 Little's law]] is the first thing to test, because we already hold a week of real numbers for it.

  Next step is not a book, it is the conversation with [[Bao Nguyen]] about which of the three our data can answer at all.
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
Objective: A dispatcher's exception list and a support inbox are both queues, and I have been treating them as lists. **Three questions, written down so that I stop carrying them around.** No answers yet.
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🧮
created: 2025-11-09
updated: 2025-11-09
demo: true
---

```sylvics-view
EntityDashboardHero
```
