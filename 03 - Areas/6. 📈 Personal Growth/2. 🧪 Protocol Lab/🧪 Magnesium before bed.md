---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: 🟢 Concluded
Start_Date: 2025-07-14
Duration_Days: 21
Cover:
Protocol:
  - text: One tablet after dinner, as the label says, nothing more
    completed: true
  - text: Everything else in the wind-down stays the same
    completed: true
  - text: Write the hours down each morning before I decide how I feel
    completed: true
  - text: Change one thing only
    completed: false
Hypothesis: "If I take [[💊 Magnesium]] after dinner for three weeks and change nothing else, my sleep goes up by more than the noise. A personal trial with a sample of one, written down so that I do not later remember it as having worked."
Metric_Name: Hours of sleep
Metric_Baseline: 6.5
Metric_Baseline_Label: Week before
Metric_Log:
  - date: 2025-07-14
    time: "06:30"
    value: 7.0
  - date: 2025-07-16
    time: "06:30"
    value: 6.25
  - date: 2025-07-20
    time: "06:30"
    value: 8.0
  - date: 2025-07-23
    time: "06:30"
    value: 6.5
  - date: 2025-07-27
    time: "06:30"
    value: 8.25
  - date: 2025-07-29
    time: "06:30"
    value: 6.5
  - date: 2025-07-31
    time: "06:30"
    value: 8.0
  - date: 2025-08-03
    time: "06:30"
    value: 8.5
Observation_Log:
  - date: 2025-08-03
    text: "Last night of the trial: eight and a half hours. Also the first weekend in a month I wanted to do something on. I know which of those I believe."
  - date: 2025-07-27
    text: Week two averaged about seven and a quarter hours. It also contained lunch with Leona, a pair of binoculars and a film. Good luck separating those.
  - date: 2025-07-20
    text: "Week one: just over seven hours a night, against about six and a half the week before. The week before was 34 degrees in the flat."
  - date: 2025-07-16
    text: Six and a quarter hours. Awake at four about issue 44. The tablet has no opinion on newsletters.
  - date: 2025-07-14
    text: Started. The heat broke yesterday, which is the worst possible day to begin measuring sleep.
Final_Conclusion: |-
  **A shrug, written down.** Sleep went up every week: roughly 7.1, then 7.3, then 7.7 hours. I cannot give any of it to the tablet.

  What else changed in the same three weeks:

  - the heat wave ended the day before I started
  - Jonas began coming home before ten
  - the flat weeks lifted somewhere around the 24th
  - the phone went back to the hall more nights than not

  Rule four of my own protocol was *change one thing only*, and the month changed five. **Nothing I could separate from the heat ending.**

  Not continuing. The notes are under [[💊 Magnesium]], and [[⚕️ Sleep wind-down]] stays as it was. This is a record of one person's three weeks and not a finding about anything.

  For the record of what else was going on: [[🗞️ Heat closes Estuary Lido early for a week]] covers the heat, and the phone rule is [[🔹 Phone out of the bedroom]].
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
Duration_Value: 3
Duration_Unit: Weeks
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#A855F7"
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🌙
created: 2025-07-14
updated: 2025-08-03
demo: true
---

```sylvics-view
EntityDashboardHero
```
