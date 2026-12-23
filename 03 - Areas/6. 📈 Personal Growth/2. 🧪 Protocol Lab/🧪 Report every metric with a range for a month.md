---
sylvics-fullscreen: true
sylvics-up: "[[🧪 0. Protocol Lab Masterpage]]"
tags:
  - experiment
Experiment_Status: 🟡 Active
Start_Date: 2025-11-03
Duration_Days: 60
Cover:
Protocol:
  - text: Every number in the stand-up and the weekly update gets a range, then the middle
    completed: true
  - text: "If I do not know the range, I say so and ask [[Bao Nguyen]]"
    completed: true
  - text: No ranges invented to look careful
    completed: true
  - text: Note each time somebody else asks for one
    completed: true
  - text: Do the same in conversation, not only on slides
    completed: false
Hypothesis: |-
  If every number I say or write at work for a month comes with its range, **nobody will stop me, and at least one decision will go differently.** It is [[💎 An interval is more honest than a point]] applied to my own stand-up, the week I am telling 2,300 strangers to do the same in [[📝 Issue 50 - An interval is a kindness]].

  Most of the numbers come from [[📂 Carrier Scorecards discovery]], where a score without a range is the whole danger.

  Planned for November. Extended to the end of the year on the 30th.
Linked_Skill: "[[♦️ Statistics for decisions]]"
Metric_Name: People asking for range
Metric_Log:
  - date: 2025-11-07
    time: "16:00"
    value: 0
  - date: 2025-11-14
    time: "16:00"
    value: 1
  - date: 2025-11-21
    time: "16:00"
    value: 1
  - date: 2025-11-28
    time: "16:00"
    value: 2
  - date: 2025-12-05
    time: "16:00"
    value: 2
  - date: 2025-12-12
    time: "16:00"
    value: 3
  - date: 2025-12-19
    time: "16:00"
    value: 3
Observation_Log:
  - date: 2025-12-19
    text: Last update of the year. Seven numbers, seven ranges. Zainab Karimi's draft had them too, unprompted. Leaving this open into January, when the build decision is due.
  - date: 2025-12-11
    text: Year-end review. Katarina quoted one of my ranges back to me, lower end first. I did not point it out.
  - date: 2025-11-30
    text: A month. Every number in the weekly update has had a range. Two people now ask for it when it is missing. Still running.
  - date: 2025-11-21
    text: Metrics workshop. Said that a carrier's on-time score was somewhere between 81 and 93 percent on 40 loads, and the room went quiet in a useful way.
  - date: 2025-11-13
    text: Prototype review. The weighting confuses everyone, and the ranges on small carriers are so wide that two of them overlap completely. That is not a presentation problem. That is the finding.
  - date: 2025-11-03
    text: Day one. Three numbers in the stand-up, three ranges, one raised eyebrow.
Final_Conclusion: |-
  **Not final: the experiment runs until the build decision in January.** The verdict after seven weeks, so that the open status is not an excuse for having none.

  - **Nobody stopped me.** One raised eyebrow on day one, and nothing since.
  - **One decision has already gone differently.** At the prototype review the ranges on the small carriers overlapped completely, which turned *the weighting is confusing* into *we cannot rank these two at all*. That is a finding about [[📂 Carrier Scorecards discovery]], not about slides.
  - **It spreads without being asked for.** The number I track is how many people now ask for the range when it is missing: 0 in the first week, **3** by 19 December.

  What I have not managed is rule five. In conversation I still say the middle and stop.

  The claim stays as written in [[💎 An interval is more honest than a point]]. I will close this when the decision is made and I can say whether the ranges changed it.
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
Duration_Value: 2
Duration_Unit: Months
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#A855F7"
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 📏
created: 2025-11-03
updated: 2025-12-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
