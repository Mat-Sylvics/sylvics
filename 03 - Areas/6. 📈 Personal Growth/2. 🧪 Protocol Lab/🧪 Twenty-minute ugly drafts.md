---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: 🟢 Concluded
Start_Date: 2025-06-30
Duration_Days: 30
Cover:
Protocol:
  - text: Timer at twenty minutes. Write the worst version of the whole thing
    completed: true
  - text: No backspace, no looking anything up. Square brackets where a fact is missing
    completed: true
  - text: Walk away for an hour before editing
    completed: false
  - text: Count it towards the 300 words only if it was the first writing of the day
    completed: true
Hypothesis: "A deliberately bad draft, written in twenty minutes without the backspace key, gets me to a finished piece sooner than a careful first page does. From [[🔍 Draft badly on purpose for twenty minutes]]."
Metric_Name: Minutes per draft
Metric_Result: "4 runs, each twenty minutes or less"
Metric_Log:
  - date: 2025-06-30
    time: "09:00"
    value: 19
  - date: 2025-07-01
    time: "09:00"
    value: 20
  - date: 2025-07-02
    time: "09:00"
    value: 20
  - date: 2025-07-29
    time: "09:00"
    value: 20
Observation_Log:
  - date: 2025-07-31
    text: Issue 44 sent. The ugly draft from Tuesday was 600 words and about 350 of them survived. Month over.
  - date: 2025-07-16
    text: Nothing drafted since the 2nd. The timer does not help when there is nothing to say badly. Skipping tomorrow's issue.
  - date: 2025-07-03
    text: Issue 43 out. The fast draft had stated one thing about significance more firmly than is true, and it survived my edit. Mei Lin Chen's correction went in before sending.
  - date: 2025-07-01
    text: Issue 43, twenty minutes at the kitchen table. Terrible, complete, and Noor had it by the evening.
  - date: 2025-06-30
    text: First run on page five of the Q3 plan. Nineteen minutes to write, an hour to edit, and better than Friday's careful attempt would have been.
Final_Conclusion: |-
  **It works on a draft and does nothing for a blank.** Four runs in a month, two of them newsletter issues: [[📝 Issue 43 - Significant is not the same as true]] and issue 44.

  - *For:* each run produced a whole bad thing in twenty minutes or less, and a whole bad thing is easier to fix than half a good one.
  - *Against:* speed writes with false confidence. The one factual slip of the summer came out of a fast draft.
  - *The gap:* three weeks in July with no runs at all. The method needs something to be said. It cannot supply it.

  Kept as an option, not a rule. It counts towards [[🔹 Write 300 words]] on the days it is the first thing I write. And anything with a number in it gets a slow second read.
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
Duration_Value: 1
Duration_Unit: Months
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#A855F7"
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: ⏲️
created: 2025-06-30
updated: 2025-07-31
demo: true
---

```sylvics-view
EntityDashboardHero
```
