---
sylvics-fullscreen: true
sylvics-up: "[[🔭 0. Explorations Masterpage]]"
tags:
  - exploration
Exploration_Status: ⚫ Concluded
Linked_Skill: ""
Action_Items:
  - text: Find five first-person accounts by people with ordinary jobs, not founders between companies
    completed: true
  - text: "For each: length, money, structure, what they made, what they regretted"
    completed: true
  - text: Write down what the good ones share
    completed: true
  - text: Do the fear-setting exercise on my own version
    completed: true
  - text: "Redo the sum: how many months does 18,000 actually buy"
    completed: true
  - text: Talk to Jonas with a proposal, not a mood
    completed: true
Curiosity_Log:
  - date: 2025-12-28 21:00
    text: "Decided, with the Köln Concert on. The shape we chose is the shape the two good accounts had: a fixed start, a fixed end, one thing to make."
  - date: 2025-12-21 10:40
    text: The sum. At what the time off I actually want would cost, the fund is four months and not six. Oddly this helps. Four months with a manuscript is a plan. Six months was a wish.
  - date: 2025-12-20 15:30
    text: "Fear-setting, on paper. The worst cases are dull and repairable: the job is not held, the book is bad. The cost of not going is the one I could not write a repair for."
  - date: 2025-12-07 09:00
    text: Re-read my notes on all five. Two were happy, two were wistful and one was a warning. The warning had the most money and the longest time.
  - date: 2025-11-30 14:20
    text: "Read five accounts this afternoon. None of them deserves a source note, they are blog posts by strangers, but together they are a small sample. First question: why do the ones with no plan describe the first month as the worst of their lives?"
Linked_Files:
  - "[[❓ Sabbatical next year or the year after]]"
  - "[[⭐ Write a short book]]"
  - "[[🎯 Fill the sabbatical fund to 18,000 euros]]"
  - "[[🧭 Fear-setting]]"
Duration_Value: 4
Duration_Unit: Weeks
Start_Date: 2025-11-30
Conclusion: |-
  **Four months, from September 2026, for the book.** That is [[📜 Take the sabbatical from September 2026]], and the reason for it is [[⭐ Write a short book]].

  What this exploration contributed was the shape and not the courage: a fixed end, one thing to make, a weekly routine I already have. The courage came from the sum in [[✏️ Jot - 18,000 is four months not six]].

  Still thin: how to tell Katarina, and when.

  ### What the good ones had in common

  Five accounts is an anecdote with a spreadsheet. With that said, the two that read as good had the same four features and the warning had none of them:

  1. **A date to go back.** Three to five months, announced in advance. Open-ended time dissolved.
  2. **One piece of work with an end.** A manuscript, a course built, a boat repaired. Not *figure things out*.
  3. **A weekly shape from day one.** Mornings for the work, something physical, one fixed social thing. Both of them said the routine mattered more than the freedom.
  4. **Money decided beforehand.** A number, in a separate account, and no checking it weekly.

  The regrets were consistent too: starting with a long trip (it used the best energy), and telling nobody what they were making.

  **What it produced:** [[📜 Take the sabbatical from September 2026]], [[✏️ Jot - 18,000 is four months not six]], [[📝 Issue 54 - A sabbatical is a stock too]].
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
Objective: "The fund is nearly full and the question in [[❓ Sabbatical next year or the year after]] is still open. Before deciding when, **I want to know what a sabbatical that worked looked like from the inside**: how long, what shape, what people wished they had done differently."
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🗺️
created: 2025-11-30
updated: 2025-12-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
