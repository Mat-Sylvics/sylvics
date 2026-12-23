---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions II Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions II Hub]]"
Lecture_Status: 🌟 Mastered
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 0
SRS_History: [2025-11-12, 2025-11-16, 2025-11-24, 2025-12-07]
Last_Review: 2025-12-07
Slides_PDF: "[[🎓 Lecture 17 - Small samples and shrinkage - Handout.pdf]]"
Quick_Jots: |-
  - small samples produce the extremes. best AND worst. always
  - the best hospital, school, bakery in any league table is usually a small one. so is the worst
  - that is not quality. that is n
  - fix: **shrink** each estimate toward the overall average, more when there is less data
  - big sample → keeps its own number. tiny sample → mostly the average
  - it is regression to the mean (week 1) done on purpose, in advance
  - this is the answer to Gideon. THIS IS THE ANSWER TO GIDEON. wrote that in the margin and Rasmus looked over
  - shrinking is Bayes: the overall average is the prior
Key_Takeaways: |-
  1. Rank anything by a rate and the top and bottom fill up with **small samples**. The ranking is measuring size.
  2. **Shrinkage:** pull each estimate toward the group average in proportion to how little data it rests on.
  3. It makes every individual estimate slightly biased and the whole set far more accurate. That trade is worth it almost every time.
  4. For a scorecard: a carrier with six loads should be shown mostly as *an average carrier we know little about*, with a wide range, and not ranked at all.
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
  - text: "Bring shrinkage to [[📌 Analyse scorecard weightings with Bao]]"
    completed: true
  - text: Sketch what a shrunk score looks like on the prototype for Tomasz
    completed: true
  - text: Work out how many loads a carrier needs before its own number counts for more than half
    completed: true
  - text: Write to Gideon Asante with the idea, in plain words, no formula
    completed: false
  - text: "Capture [[🔍 Show carrier scores as ranges, not ranks]]"
    completed: true
syl-icon: 🤏
created: 2025-11-11
updated: 2025-12-07
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The league table problem
>
> Hale's company bought flour from 40 mills and ranked them by rejected deliveries. Every year the worst three were tiny mills. Every year they were dropped. Every year three *different* tiny mills came bottom.
>
> A mill with 5 deliveries and 2 rejected: 40 %. A mill with 500 and 60 rejected: 12 %. The first is not three times worse. We just know almost nothing about it.
>
> ## Shrinkage
>
> $$\text{estimate} = w \times \text{own rate} + (1 - w) \times \text{overall rate}, \qquad w = \frac{n}{n + k}$$
>
> *k* says how much data it takes before we trust a unit's own number as much as the average. Here k = 30, overall rate 12 %.
>
> | Mill | Deliveries | Raw rate | Weight on own | Shrunk |
> |---|---:|---:|---:|---:|
> | Small | 5 | 40 % | 0.14 | **16 %** |
> | Large | 500 | 12 % | 0.94 | 12 % |
> | Large and bad | 500 | 30 % | 0.94 | **29 %** |
>
> The small mill moves from catastrophic to slightly worrying. The large bad one barely moves, because it has earned its number.
>
> ## The answer to Gideon
>
> On 22 October Gideon Asante, at one of our design partners, said that any score would punish small carriers for noise. He was right and I had no reply. This is the reply:
>
> - A carrier with six loads does not get a rank. It gets a shrunk estimate and a **wide range**.
> - As loads accumulate the range narrows and the carrier's own record takes over.
> - Nobody is punished for one bad week on a small base.
>
> Numbers I made up on the tram home, to see if it holds: six loads, two late, overall late rate 12 %. Raw 33 %. Shrunk about **16 %**. With 600 loads at the same raw rate it stays at 32 %. It holds.
>
> Goes to Bao for [[📌 Analyse scorecard weightings with Bao]] and into [[🔍 Show carrier scores as ranges, not ranks]].
>
> > [!question] The part that is not statistics
> > Shrinkage is accurate on average. Whether it is *fair* to the one small carrier who really is excellent is a different question, and I do not have that one yet.
>
> ## Questions for the instructor
>
> - Who chooses how hard to shrink? It decides who looks bad.
> - Is it fair to a genuinely excellent small supplier to be dragged to the middle?
>
> *Asked both. First: the data can estimate it, and you must publish it. Second: he said that was not a statistics question, and that I should be pleased to have found one.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
