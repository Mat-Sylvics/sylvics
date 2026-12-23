---
sylvics-fullscreen: true
sylvics-up: "[[🔭 0. Explorations Masterpage]]"
tags:
  - exploration
Exploration_Status: 🟢 Active
Linked_Skill: "[[♦️ Statistics for decisions]]"
Action_Items:
  - text: Work the taxi example in [[📐 Bayes' rule]] until I can do it on the tram
    completed: true
  - text: Watch the geometry video twice, the second time drawing the rectangle myself
    completed: true
  - text: Four lectures of the series [[Hana Kobayashi]] recommended
    completed: true
  - text: Write the prior for the Carrier Scorecards build decision before the prototype results come in
    completed: true
  - text: Lecture five onwards
    completed: false
  - text: Try one product review where every bet states its prior
    completed: false
Curiosity_Log:
  - date: 2025-12-07 09:30
    text: "Four lectures in and stalled, pleasantly. The golems stayed with me more than the code did. Open question for January: is a prior I pull out of the air better than no prior? Hana says yes, because at least it can be argued with."
  - date: 2025-11-18 21:50
    text: "Hana found the confounded variable in my course project in about four minutes. Nothing Bayesian about it, but it belongs here: my prior that the analysis was fine was far too strong and built on nothing."
  - date: 2025-10-28 22:10
    text: "Seven out of ten on the quiz. The three I lost were all the same mistake: I flipped the conditional. Probability of the evidence given the claim is not probability of the claim given the evidence, and I apparently need to be told weekly."
  - date: 2025-10-21 22:30
    text: "Lecture tonight, then [[🎬 Bayes theorem, the geometry of changing beliefs]] at the kitchen table. The formula never stayed. The picture did: a square, cut by the prior, then cut again by the evidence, and you only look at the strips that survive."
Linked_Files:
  - "[[🎬 Bayes theorem, the geometry of changing beliefs]]"
  - "[[00. Statistics for Product Decisions II Hub]]"
  - "[[📐 Bayes' rule]]"
  - "[[🎓 Lecture 14 - Updating beliefs with Bayes]]"
Duration_Value: 3
Duration_Unit: Months
Start_Date: 2025-10-21
Conclusion: |-
  Nothing concluded yet, so this is **where it stands in December**, written down so January starts from somewhere.

  - The picture beats the formula. I can now redraw the square from [[🎬 Bayes theorem, the geometry of changing beliefs]] without looking, and that is the version I will use in a room.
  - My commonest error is flipping the conditional. It cost me three quiz marks and I expect it costs me in product reviews too, only nobody marks those.
  - A stated prior is useful mainly because it can be argued with. That is [[Hana Kobayashi]]'s point, and she is the person I asked when I got stuck; she also recommended the lecture series.

  Still to earn: one product review where every bet states its prior. Until that has happened this stays active.
Dashboard_Prefix: EXPLORATION
Header_Schema:
  - color: "#A855F7"
    icon: 🚦
    label: Status
    key: Exploration_Status
    type: select
    options:
      - 📥 Inbox
      - 🟢 Active
      - ⚫ Concluded
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎓
    label: Skill
    key: Linked_Skill
    type: folder_select
    options: []
    formula: ""
    folder: 02 - Planning/2. ♟️ Strategy/3. ♦️ Skills
    hideZero: true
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
    icon: 🎯
    label: OBJECTIVE
    key: Objective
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
    label: NEXT STEPS
    key: Action_Items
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
    label: CURIOSITY LOG
    key: Curiosity_Log
    noStretch: true
    type: curiosity_log
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 🏁
    label: CONCLUSION
    key: Conclusion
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
    icon: 📚
    label: SOURCES AND NOTES
    key: Linked_Files
    type: complementary_links
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#A855F7"
    icon: 💎
    label: WHAT IT PRODUCED
    key: ""
    type: knowledge_yield
    folder: ""
    options: []
    options2: []
    width: 100%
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
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#A855F7"
Objective: |-
  Every roadmap bet I make has a prior in it that nobody writes down. **I want to be able to say what I believed before the evidence, and how far the evidence should move me**, in a product review and without a whiteboard.

  Running alongside the autumn module, which reached Bayes tonight.
Dashboard_Prefix_Color: "#d8b4fe"
syl-icon: 🎲
created: 2025-10-21
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero
```
