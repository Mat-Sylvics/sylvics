---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: 🟢 Concluded
Start_Date: 2025-08-04
Duration_Days: 19
Cover:
Protocol:
  - text: Two cups a day, the second finished by 14:00
    completed: true
  - text: Tea from Caleb's flask does count
    completed: true
  - text: Sleep written down every morning
    completed: true
  - text: Stop on the 22nd, before Slovenia ruins the data
    completed: true
Hypothesis: Two coffees, both before 14:00. If the afternoon cup has been costing me sleep, the nights of 4 to 22 August will be longer than the second half of July. I am the entire sample.
Metric_Name: Hours of sleep
Metric_Baseline: 7.27
Metric_Baseline_Label: July
Metric_Log:
  - date: 2025-08-04
    time: "06:30"
    value: 8.0
  - date: 2025-08-07
    time: "06:30"
    value: 7.0
  - date: 2025-08-10
    time: "06:30"
    value: 8.5
  - date: 2025-08-13
    time: "06:30"
    value: 7.5
  - date: 2025-08-16
    time: "06:30"
    value: 8.5
  - date: 2025-08-19
    time: "06:30"
    value: 7.25
  - date: 2025-08-20
    time: "06:30"
    value: 6.75
  - date: 2025-08-22
    time: "06:30"
    value: 7.75
Observation_Log:
  - date: 2025-08-22
    text: Nineteen nights. Average 7 hours 35 minutes, against 7 hours 16 for 14 to 31 July. Nineteen minutes.
  - date: 2025-08-20
    text: Six and three quarter hours, no coffee after noon at all. So much for a clean line.
  - date: 2025-08-16
    text: Refused Caleb's tea at the wall at half past two. He took it as a judgment on the tea.
  - date: 2025-08-07
    text: The 15:30 slump in the Thursday roadmap review is real. Ate an apple at it. The apple lost.
  - date: 2025-08-04
    text: Day one. The hard part is not the coffee, it is the walk to the machine at three, which turns out to be how I leave a meeting in my head.
Final_Conclusion: |-
  **About twenty minutes more sleep a night, and I would not bet much on it.**

  | | nights | average |
  |---|---:|---:|
  | 14 to 31 July | 18 | 7 h 16 |
  | 4 to 22 August | 19 | 7 h 35 |

  The caveats, which are most of the result:

  - **Nineteen nights.** One bad week would erase the difference.
  - The comparison period contains the magnesium trial and the tail of the flat weeks.
  - August was a better month in every way I can think of.
  - I knew which condition I was in, every single night.

  If Bao saw this he would ask for the interval, and the interval would include zero.

  Keeping it anyway, because it costs nothing and the 15:00 walk to the machine was never about coffee. Logged under [[💊 Coffee, counted]], and it sits comfortably beside [[⚕️ Sleep wind-down]].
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
Duration_Value: 19
Duration_Unit: Days
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#A855F7"
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: ☕
created: 2025-08-04
updated: 2025-08-22
demo: true
---

```sylvics-view
EntityDashboardHero
```
