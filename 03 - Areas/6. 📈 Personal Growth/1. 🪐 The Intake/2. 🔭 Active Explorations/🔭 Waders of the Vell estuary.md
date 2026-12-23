---
sylvics-fullscreen: true
sylvics-up: "[[🔭 0. Explorations Masterpage]]"
tags:
  - exploration
Exploration_Status: 🟢 Active
Linked_Skill:
Action_Items:
  - text: "Keep a list in the small notebook: date, tide, what I am sure of, what I am not"
    completed: true
  - text: Learn oystercatcher, redshank and curlew properly before anything rare
    completed: true
  - text: Go at seven on a falling tide at least once
    completed: true
  - text: Sort out curlew from whimbrel
    completed: true
  - text: An hour in the hide at Marsh End in winter, when the numbers arrive
    completed: true
  - text: Ask Edith what the binoculars have seen
    completed: true
Curiosity_Log:
  - date: 2025-11-23 08:30
    text: Cold, and suddenly there are a great many of everything. Small grey ones in a tight flock that turns white and dark together. Dunlin, I think. I wrote 'dunlin?' and I am keeping the question mark.
  - date: 2025-09-14 07:50
    text: "Sure of: oystercatcher (nothing else is that black, white and orange, or that loud), redshank (the legs, and it panics first). Not sure of: anything brown at more than a hundred metres."
  - date: 2025-08-10 07:25
    text: "The hide at Marsh End, forty minutes of nothing, then one bird close on the creek edge: bill far too long, no stripes on the crown, and then it called. **Curlew.** One question mark fewer in the notebook."
  - date: 2025-08-02 07:10
    text: A large brown wader with a down-curved bill, alone on the mud. Curlew, or whimbrel on its way south. The book says the whimbrel is smaller with a shorter bill and stripes on the crown, and that the call settles it. It did not call. See [[✏️ Jot - curlew or whimbrel]].
  - date: 2025-07-26 18:40
    text: An hour on the wall. Eight by thirty-two, heavy, the strap repaired with electrical tape. I saw perhaps six kinds of bird and could name the gulls, wrongly. What struck me was that for an hour nothing out there needed anything from me.
Linked_Files:
  - "[[🪁 Birdwatching on the estuary]]"
  - "[[🏞️ Vell Estuary]]"
  - "[[🎒 Binoculars, 8x32]]"
  - "[[🌳 Marsh End bird hide]]"
Duration_Value: 6
Duration_Unit: Months
Start_Date: 2025-07-26
Conclusion: |-
  Not a conclusion, a state of play in November. **Three I can name without the book, two more with a question mark, and a notebook that is mostly question marks.** That ratio is the interesting part: I spend my working week being asked to sound sure, and here uncertain is simply the correct entry.

  The practice lives in [[🪁 Birdwatching on the estuary]]. This note stays open for the list.

  **What it has produced so far:** [[✏️ Jot - curlew or whimbrel]], [[🔍 A hand-drawn map of the morning walk]], and the hobby itself.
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
Objective: Edith lent me her binoculars and I spent an hour on the estuary wall looking at birds I could not name. **I want to be able to name the ten commonest waders on the mud without a book**, and to be honest in the notebook about the ones I cannot.
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🐦
created: 2025-07-26
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
