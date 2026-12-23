---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: 🟢 Concluded
Start_Date: 2025-03-24
Duration_Days: 7
Cover:
Protocol:
  - text: "Three sessions as written in Bram's pencil: half the weight, half the sets"
    completed: true
  - text: Add nothing. Not a set, not a plate, not a run
    completed: true
  - text: Leave the gym by 07:40
    completed: true
  - text: Write down how the first heavy session feels before I look at the numbers
    completed: true
Hypothesis: "One easy week, taken on purpose and not because I am ill or behind, costs me nothing on the bar. [[Bram Keller]] says I will lift more the week after. I think I will lose a week."
Linked_Skill: "[[♦️ Barbell technique]]"
Metric_Name: Squat weight, kg
Metric_Log:
  - date: 2025-03-10
    time: "07:10"
    value: 72.5
  - date: 2025-03-24
    time: "07:05"
    value: 37.5
  - date: 2025-03-28
    time: "07:05"
    value: 37.5
  - date: 2025-03-31
    time: "07:10"
    value: 75
Observation_Log:
  - date: 2025-03-31
    text: "Lower A. Four fives at 75 kg, which is 2.5 more than three weeks ago, and it moved. Written before I checked the log: it felt lighter than 72.5 did."
  - date: 2025-03-28
    text: Third easy session. Bored, which Bram says is the point. Closed the launch project the same morning and noticed I was not tired.
  - date: 2025-03-26
    text: Pressing half my usual weight next to Jamila Okafor, who was not. Nobody cared but me.
  - date: 2025-03-24
    text: Squatted 37.5 kg and felt like a fraud. The rules are at the top of the sheet and the first one is that I may not add anything.
Final_Conclusion: |-
  **Bram was right and I was wrong.** The squat went from 72.5 to 75 for the same four fives, the week after doing almost nothing.

  One week, one lifter, and the launch had just ended, so I was sleeping again. I cannot separate the easy week from the end of the hard month. What I can say is that the week I was sure I would lose did not cost me anything I can find.

  What it changed is on paper elsewhere: [[🧭 Rest]] went onto the values list on 30 March, and the claim is [[💎 Rest is part of the programme and not a reward for it]]. The routine itself is [[🏋️ Deload week]], and it comes round again at the end of June.

  The number tracked is the squat working weight in kilograms: 72.5 before, 37.5 twice in the easy week, 75 after. The rules I followed are [[⚕️ Deload week rules]], and the reflection it stirred up is [[🏔️ On rest that is not earned]].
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
Duration_Unit: Weeks
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#A855F7"
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🪶
created: 2025-03-24
updated: 2025-03-31
demo: true
---

```sylvics-view
EntityDashboardHero
```
