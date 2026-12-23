---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions II Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions II Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🐥 Apprentice
SRS_Ease: 2.5
SRS_Interval: 56
SRS_Next_Review: 2026-02-01
SRS_History: [2025-10-29, 2025-11-02, 2025-11-12, 2025-11-30, 2025-12-07]
Last_Review: 2025-12-07
Slides_PDF: "[[🎓 Lecture 15 - Priors in practice - Handout.pdf]]"
Quick_Jots: |-
  - 18:30 quiz. twenty minutes. two of them I answered the question I had revised, not the one asked
  - cannot stop thinking about the committee. they met today
  - prior = pretend data. "as if I had already seen 2 passes and 8 fails"
  - then just ADD the real ones. 6 and 4 → 8 and 12 → 40 %
  - stubborn prior: 20 and 80. same ten trials → 23.6 %. barely moved
  - neither engineer is wrong. they disagreed before the data
  - **write the prior down first, with a date**
  - problem set 3 due next week. hand it in early for once
Key_Takeaways: |-
  1. A prior can be written as **pretend data**: *I believe this as strongly as if I had already seen 2 successes and 8 failures.*
  2. Updating is then addition. New successes on one pile, new failures on the other.
  3. A weak prior is overruled by ten observations. A stubborn one barely moves. Choosing how stubborn is the honest part and nobody can do it for you.
  4. 7 out of 10 on the quiz, on a day when my attention was in a meeting room across the city.
tags:
  - lecture
Strip_Emojis: true
Centered_Title: false
Immersive_Header: Standard
Header_Schema:
  - color: "#4f46e5"
    icon: 🚦
    label: Status
    key: Lecture_Status
    type: select
    options:
      - 🔴 To Capture
      - 🟡 Capturing
      - 🟢 Captured
      - 🔵 Formatting
      - 🟣 Formatted
      - 🟠 Studying
      - 🌟 Mastered
      - ⚪ Dropped
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🧠
    label: Mastery
    key: Mastery
    type: select
    options:
      - 🥚 Novice
      - 🐥 Apprentice
      - 🦅 Adept
      - 🐉 Master
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Last Review
    key: Last_Review
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
Dashboard_Layout:
- color: '#4f46e5'
  icon: 📋
  label: Overview
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#4f46e5'
  icon: 🎯
  label: KEY TAKEAWAYS
  key: Key_Takeaways
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#4f46e5'
  icon: ⚡
  label: QUICK JOTS
  key: Quick_Jots
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#4f46e5'
  icon: ☑️
  label: HOMEWORK
  key: Action_Items
  type: action_items
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#4f46e5'
  icon: 🧾
  label: Details
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#4f46e5'
  icon: 📄
  label: SLIDES
  key: Slides_PDF
  type: pdf_viewer
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#4f46e5'
  icon: 🔗
  label: Links
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#4f46e5'
  icon: 📌
  label: COURSEWORK
  key: ''
  type: custom_dataview
  folder: 📌 0. Tasks Masterpage
  options:
  - TABLE WITHOUT ID link(file.path, regexreplace(file.name, "^[^-]+- ", "")) AS "Assignment or exam", Task_Status AS "Status", dateformat(due-date, "yyyy-MM-dd") AS "Date", Grade FROM "02 - Planning/3. 🚀 Execution/2. 📌 Tasks" WHERE Related_Course AND contains(string(Related_Course), "00. " + regexreplace(this.file.folder, "^.*/", "") + " Hub") AND !contains(string(Task_Status), "Archived") SORT due-date ASC LIMIT 20
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#4f46e5'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  notInText: true
- color: '#4f46e5'
  icon: ⏹️
  label: END OF TABS
  key: ''
  type: end_tabs
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#4f46e5'
  icon: 📝
  label: LECTURE NOTES
  key: ''
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Action_Items:
  - text: "Do [[📌 Statistics II - Problem set 3 - Priors on paper]] by hand, all three updates"
    completed: true
  - text: "Go over the three I dropped in [[📌 Statistics II - Bayes quiz]]"
    completed: true
  - text: "Add tonight's worked example to [[🔭 Bayesian thinking for product bets]]"
    completed: true
  - text: Write down a prior for the scorecard prototype sessions before they start
    completed: true
syl-icon: 🎚️
created: 2025-10-28
updated: 2025-12-07
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Quiz night
>
> [[📌 Statistics II - Bayes quiz]] at 18:30, twenty minutes. **7 of 10.** Lost one to arithmetic and two to reading the question as if it were the one I had revised.
>
> The calibration committee met today, without me, as it should. I thought about it through most of the quiz and all of the break.
>
> ## Priors as pretend data
>
> A new packing line. Before any trials the engineers think about one run in five will pass first time.
>
> - Mild prior: as if 2 passes and 8 fails already seen. Mean **20 %**
> - Then 10 real trials: 6 pass, 4 fail
> - Posterior: 8 passes, 12 fails. Mean **40 %**
>
> ## The same data, a stubborn prior
>
> - Stubborn prior: as if 20 passes and 80 fails. Still 20 %
> - Same 10 trials
> - Posterior: 26 passes, 84 fails. Mean **23.6 %**
>
> Same evidence. One engineer has doubled her estimate and the other has shrugged. Neither made an error. They disagreed *before* the data about how much they already knew.
>
> ## Hale's rule
>
> State the prior before you see the result, in writing, with a date. Otherwise you will discover afterwards that you had always believed whatever happened.
>
> > [!note]
> > Problem set 3 has a deliberately stubborn prior in it. Due next week. I intend to hand it in early, which I am writing here so that it is embarrassing if I do not.

```sylvics-view
EntityDashboardHero | {section: 1}
```
