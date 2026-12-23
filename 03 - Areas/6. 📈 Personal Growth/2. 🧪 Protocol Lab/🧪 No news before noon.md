---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: 🟡 Active
Start_Date: 2025-09-08
Duration_Days: 28
Cover:
Protocol:
  - text: No news app, site or newsletter before 12:00
    completed: true
  - text: The tram is for the book or the window
    completed: true
  - text: If someone tells me something happened, that is conversation, not news
    completed: true
  - text: Weekends are included
    completed: false
Hypothesis: |-
  The morning is already protected from the inbox by [[🔹 Walk before screens]]. The news gets in anyway, on the tram. If nothing from [[💳 Newspaper, digital]] is opened before 12:00, the first hour at the desk stays mine, and I miss nothing that mattered.

  The claim being tested is [[💎 The first hour of the day decides who owns the rest]].
Metric_Name: Workdays kept, per week
Metric_Log:
  - date: 2025-09-12
    time: "12:00"
    value: 4
  - date: 2025-09-19
    time: "12:00"
    value: 4
  - date: 2025-09-26
    time: "12:00"
    value: 5
  - date: 2025-10-03
    time: "12:00"
    value: 5
Observation_Log:
  - date: 2025-10-05
    text: "Four weeks done and I never closed it. Workdays: kept, eighteen of twenty. Weekends: dropped the rule. Saturday's paper at Lantern Coffee is a pleasure and not a leak."
  - date: 2025-09-26
    text: Submitted the case at 16:10 having read no news all day, and did not notice until the evening.
  - date: 2025-09-17
    text: Broke it on the tram, on six and a half hours of sleep. Twelve minutes of headlines and I arrived at Quay House already arguing with someone I have never met.
  - date: 2025-09-12
    text: "First week: four workdays of five. The thing I miss is not information. It is having something to do with my hands at the tram stop."
  - date: 2025-09-08
    text: Day one held, mostly because I was busy being frightened of my own inbox.
Final_Conclusion: |-
  **Verdict so far: kept on workdays, dropped at weekends, and never formally closed.**

  - Workdays held on **18 of 20**. The two misses were both short nights, and both cost me the first hour exactly as predicted.
  - I missed nothing that mattered. Anything large reached me by lunchtime through a person, which the rules count as conversation.
  - The weekend rule was wrong from the start. Saturday's paper at the café is a pleasure and not a leak, so that line of the protocol stays unticked on purpose.

  What I cannot separate: these were also the four weeks of writing the case, when I had no attention to spare for headlines anyway.

  It supports [[💎 The first hour of the day decides who owns the rest]] as far as one person's month can. The status stays active because I am still doing it; [[💳 Newspaper, digital]] is now a lunchtime thing, after [[🔹 Walk before screens]] and the first block at the desk.
Dashboard_Prefix: EXPERIMENT
Header_Schema:
  - color: "#A855F7"
    icon: 🚦
    label: Status
    key: Experiment_Status
    type: select
    options:
      - ⚪ Planned
      - 🟡 Active
      - 🟢 Concluded
      - ⚫ Abandoned
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📊
    label: Metric
    key: Metric_Name
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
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
    icon: 🔬
    label: HYPOTHESIS
    key: Hypothesis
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
    label: PROTOCOL
    key: Protocol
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
    label: OBSERVATIONS
    key: Observation_Log
    noStretch: true
    type: curiosity_log
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 📊
    label: MEASUREMENTS
    key: Metric_Log
    type: Quantitative Metric
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 🏁
    label: CONCLUSION
    key: Final_Conclusion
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
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 50%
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
Duration_Value: 4
Duration_Unit: Weeks
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#A855F7"
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 📰
created: 2025-09-08
updated: 2025-10-05
demo: true
---

```sylvics-view
EntityDashboardHero
```
