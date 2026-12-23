---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: 🟢 Concluded
Start_Date: 2025-02-24
Duration_Days: 28
Cover:
Protocol:
  - text: The 2.1 km loop before any screen, same route, no headphones
    completed: true
  - text: No writing until I am back at the kitchen table
    completed: true
  - text: Count the words at 09:30 and write the number down, including the zeros
    completed: true
  - text: Note last night's sleep beside it
    completed: true
  - text: No changing the rules before 23 March
    completed: true
Hypothesis: |-
  **The writing follows the walk, and not the other way round.** For four weeks I may only write after the estuary loop. Prediction, written down before day one: on walk days I reach 300 words, on no-walk days I mostly do not, and a bad night matters less than I think.

  It is wrong if the no-walk days write just as well, or if the short nights sink the writing whether I walk or not.
Metric_Name: Words by 09:30
Metric_Result: "21 of 24 walk days with words; 2 of 4 without"
Metric_Log:
  - date: 2025-02-24
    time: "09:30"
    value: 400
  - date: 2025-02-27
    time: "09:30"
    value: 340
  - date: 2025-03-03
    time: "09:30"
    value: 460
  - date: 2025-03-07
    time: "09:30"
    value: 0
  - date: 2025-03-10
    time: "09:30"
    value: 0
  - date: 2025-03-12
    time: "09:30"
    value: 320
  - date: 2025-03-15
    time: "09:30"
    value: 380
  - date: 2025-03-19
    time: "09:30"
    value: 0
  - date: 2025-03-21
    time: "09:30"
    value: 350
  - date: 2025-03-23
    time: "09:30"
    value: 520
Observation_Log:
  - date: 2025-03-23
    text: Final tally. 24 walk days, 21 of them with words. 4 no-walk days, 2 with words. Six nights under seven hours, and I wrote after all six, because I walked after all six.
  - date: 2025-03-19
    text: Walked, but read messages on the estuary wall because the retro was at ten. No words. So the cue may not be the walking. It may be the not-looking.
  - date: 2025-03-12
    text: Four hours of sleep after the rollback. Walked at 06:30 out of habit and wrote 320 words about a duplicate exception at the kitchen table. I would have bet money against this day.
  - date: 2025-03-10
    text: Second day without the loop, both before launch. No words either day. The walk and the writing fall over together, which is either the result or a warning about the result.
  - date: 2025-03-01
    text: Six days in. The loop feels like a delay until about the footbridge, and after that it stops feeling like anything.
  - date: 2025-02-24
    text: Day one. Loop at 06:00, gym at 07:00, table by 08:40, and 400 words of issue 34 by half past nine. As predicted, which proves nothing yet.
Final_Conclusion: |-
  **Supported, and not in the way I expected.** I thought sleep was the thing that decided a writing morning. Over these four weeks **the walk predicted the writing better than sleep did**:

  - walk days with words: 21 of 24
  - no-walk days with words: 2 of 4
  - nights under seven hours: 6, all walked, all written
  - nights of eight hours or more: 5, and one of those was a zero

  A short night with a walk beat a long night without one.

  > [!note] What I cannot claim
  > Four no-walk days is not a sample. And the two worst of them were the days before launch, when nothing would have been written anyway. The walk and the writing may simply share a cause.

  James says, in [[📕 The Principles of Psychology, chapter IV - Habit]], that a new habit should be allowed no exception until it is rooted: [[💬 Never suffer an exception to occur]]. I allowed four, and the habit survived them, so I am keeping the rule and arguing with the maxim. The loop stays as [[🔹 Walk before screens]], with [[🔹 Write 300 words]] bolted to the end of it. The reasoning went into [[💎 A habit needs a fixed cue more than it needs motivation]].

  My reading notes on the chapter are in [[📖 James on habit]].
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
syl-icon: 🚶
created: 2025-02-24
updated: 2025-03-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
