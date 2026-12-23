---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: 🟢 Concluded
Start_Date: 2025-02-03
Duration_Days: 30
Cover:
Protocol:
  - text: Phone on the hall shelf by 22:00, charger and all
    completed: true
  - text: A proper alarm clock by the bed
    completed: true
  - text: Twenty pages instead, as in the wind-down
    completed: true
  - text: Hotel nights do not count either way
    completed: true
Hypothesis: If the phone charges on the hall shelf, I fall asleep sooner and sleep longer. Thirty days, from 3 February to 4 March, counted honestly.
Metric_Name: Nights in hall, per week
Metric_Result: "16 of 28 nights in the hall"
Metric_Log:
  - date: 2025-02-09
    time: "22:00"
    value: 4
  - date: 2025-02-16
    time: "22:00"
    value: 1
  - date: 2025-02-23
    time: "22:00"
    value: 4
  - date: 2025-03-02
    time: "22:00"
    value: 7
  - date: 2025-03-04
    time: "22:00"
    value: 0
Observation_Log:
  - date: 2025-03-04
    text: Day thirty. 16 nights of the 28 that counted. Not last night, as it happens. Keeping it.
  - date: 2025-02-24
    text: "A full week begins. What I notice is the morning: no inbox in bed, so the walk comes first without an argument."
  - date: 2025-02-16
    text: The slip week. Six nights running with the phone on the pillow, reading the incident channel at one in the morning. The first night back in the hall I slept seven and three quarter hours.
  - date: 2025-02-03
    text: "Day one, lost on a technicality: carried it back to bed at 22:50 to set the 04:40 alarm for Rotterdam. Bought a nine-euro alarm clock at [[🛒 Brandt & Sons Ironmongers]] the week after."
Final_Conclusion: |-
  **Kept, for a reason I did not predict.** I cannot show that I slept longer: February was the month of the slip, and the bad nights were bad with or without the phone. What changed was the other end of the day. No phone by the bed means no inbox before the loop.

  The number above is nights out of the bedroom per week. The dip is the week of 10 February, and it tells me the rule fails exactly when I most want it.

  It stops being an experiment and becomes [[🔹 Phone out of the bedroom]], one line of [[⚕️ Sleep wind-down]]. The sentence for when I reach for it is [[💭 When I am home I am home]].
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
Duration_Value: 30
Duration_Unit: Days
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#A855F7"
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 📵
created: 2025-02-03
updated: 2025-03-04
demo: true
---

```sylvics-view
EntityDashboardHero
```
