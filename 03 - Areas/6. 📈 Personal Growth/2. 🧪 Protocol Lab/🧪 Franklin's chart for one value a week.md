---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: ⚫ Abandoned
Start_Date: 2025-06-02
Duration_Days: 21
Cover:
Protocol:
  - text: "A grid in the back of the notebook: seven columns, one row per value"
    completed: true
  - text: One value has the week. Only that row is judged
    completed: true
  - text: Marks at shutdown, in pen
    completed: true
  - text: Eight weeks, one for each value
    completed: false
Hypothesis: Franklin kept a little book with a page for each of his thirteen virtues, a column for each day, and a black spot for every fault. One virtue a week. If I do the same with my eight values, a mark for every day I fall short, **the marks will thin out within the week**, and I will notice the value more often when it counts.
Metric_Name: Marks per day
Metric_Result: "Marks thinned out: 3 on 3 June, none in the Candour week"
Metric_Log:
  - date: 2025-06-02
    time: "18:00"
    value: 1
  - date: 2025-06-03
    time: "18:00"
    value: 3
  - date: 2025-06-06
    time: "18:00"
    value: 0
  - date: 2025-06-10
    time: "18:00"
    value: 0
  - date: 2025-06-13
    time: "18:00"
    value: 0
  - date: 2025-06-17
    time: "18:00"
    value: 1
  - date: 2025-06-20
    time: "18:00"
    value: 2
  - date: 2025-06-22
    time: "18:00"
    value: 0
Observation_Log:
  - date: 2025-06-22
    text: Stopped, on the train back from Averley. Three weeks of eight. The grid stays in the notebook as evidence.
  - date: 2025-06-20
    text: Rest week. Marked myself for refreshing the subscriber count at Mum's table. Fair. Then caught myself closing the laptop so that I would not have to mark it again, which is not rest, it is bookkeeping.
  - date: 2025-06-15
    text: "Candour week: seven clean boxes. I do not believe them. By Wednesday I had quietly decided that candour meant whatever I had already said."
  - date: 2025-06-03
    text: Mum's operation. Three marks against Steadiness for a day I could not concentrate. A chart that fines me for worrying about my mother is measuring the wrong thing.
  - date: 2025-06-02
    text: Week one is Steadiness, which felt like a joke by lunchtime.
Final_Conclusion: |-
  **Abandoned after three weeks, and I know why.**

  The marks did thin out. That was the problem. In the week I gave to [[🧭 Candour]] the row stayed clean because I had started *managing the row*: softening what counted as a fault, and steering round the one conversation that might have earned a mark either way. A clean week of candour that was less candid than the week before it.

  1. A daily mark turns a value into a quota.
  2. A quota can be met by redefining it.
  3. I am good at redefining things. It is most of my job.

  Franklin admits he never reached the perfection he was after and thought himself better for the attempt. I believe him. He also had a great deal more patience with ledgers than I do.

  Kept from this: the claim [[💎 A scorecard helps until it becomes the goal]], which is going to matter at work sooner than I would like. Not kept: the grid. I gave up on [[📕 The Autobiography of Benjamin Franklin]] itself the day before, halfway through.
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
syl-icon: 📒
created: 2025-06-02
updated: 2025-06-22
demo: true
---

```sylvics-view
EntityDashboardHero
```
