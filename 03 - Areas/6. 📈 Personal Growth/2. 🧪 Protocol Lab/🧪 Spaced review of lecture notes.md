---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
  - spaced-repetition
Experiment_Status: 🟢 Concluded
Start_Date: 2025-04-28
Duration_Days: 42
Cover:
Protocol:
  - text: First pass within a day of each lecture, on the Wednesday tram
    completed: true
  - text: Then at three days, one week and two weeks. Every card carries its next date
    completed: true
  - text: Twenty-five minutes, Monday, Thursday and Sunday. Stop when the timer stops
    completed: true
  - text: Answer aloud before turning the card. Mumbling counts as wrong
    completed: true
  - text: No rereading the slides as a substitute
    completed: false
Hypothesis: "Short reviews at widening gaps will leave more of the course in my head on 10 June than the two long evenings of rereading that produced a **68** in April. Measured the only way I can: the share of due cards I get right each Sunday, and then the exam."
Metric_Name: Due cards right, %
Metric_Log:
  - date: 2025-05-04
    time: 19:30
    value: 52
  - date: 2025-05-11
    time: 19:30
    value: 58
  - date: 2025-05-18
    time: 19:30
    value: 63
  - date: 2025-05-25
    time: 19:30
    value: 47
  - date: 2025-06-01
    time: 19:30
    value: 66
  - date: 2025-06-08
    time: 19:30
    value: 78
Observation_Log:
  - date: 2025-06-17
    text: "Result: 74. Six points up on the midterm. The sampling question, the one I blanked on in April, was the one I knew."
  - date: 2025-06-08
    text: Last Sunday pass, by video with Rasmus from Mum's kitchen in Averley. 78 percent of due cards. The ones I still miss are all about power.
  - date: 2025-05-27
    text: "Mock final: 70. First mark this year that I predicted within three points."
  - date: 2025-05-25
    text: Back from Lisbon to 61 due cards and under half of them right. A week away is exactly the gap Ebbinghaus drew. Annoying to be a data point.
  - date: 2025-05-11
    text: Broke rule five. Reread the confidence interval slides for forty minutes because it felt like work. It was not.
  - date: 2025-04-28
    text: Lectures one to three done today, each with a date for the next pass. About 90 cards so far. Standard error gets four of them.
Final_Conclusion: |-
  **Midterm 68, final 74.** I would like that to be the experiment working. Honestly it is two exams, and the first was sat three weeks after a launch.

  What I trust more than the six points:

  - The Sunday number went from **52 to 78 percent**, with one dip that has an obvious cause (Lisbon).
  - I knew the standard error question cold, and that card had come round five times.
  - Twenty-five minutes three times a week was easier to protect than one long evening. [[🔹 Statistics practice, 25 minutes]] was the part that held.

  What I would not do again: write a card for everything. The [[Statistics flashcard deck]] reached about 140 cards and a third of them test wording, not understanding.

  The design is from [[🔬 Memory - A Contribution to Experimental Psychology]], and the idea is filed under [[🧩 Forgetting curve]]. Keeping the method for the autumn module. The exam itself is [[📌 Statistics I - Final exam]].

  Course notes and lectures: [[00. Statistics for Product Decisions I Hub]].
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
Duration_Value: 6
Duration_Unit: Weeks
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#A855F7"
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🗂️
created: 2025-04-28
updated: 2025-06-17
demo: true
---

```sylvics-view
EntityDashboardHero
```
