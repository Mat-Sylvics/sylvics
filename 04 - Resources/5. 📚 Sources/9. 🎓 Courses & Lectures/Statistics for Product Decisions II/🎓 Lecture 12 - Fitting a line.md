---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions II Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions II Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🐥 Apprentice
SRS_Ease: 2.5
SRS_Interval: 56
SRS_Next_Review: 2026-01-31
SRS_History: [2025-09-24, 2025-09-28, 2025-10-05, 2025-10-19, 2025-11-16, 2025-12-06]
Last_Review: 2025-12-06
Slides_PDF: "[[🎓 Lecture 12 - Fitting a line - Handout.pdf]]"
Quick_Jots: |-
  - quiz first, ten minutes on regression to the mean. felt fine
  - forty batches, oven temperature against breakage
  - line: −9.0 + 0.08 × temp
  - least squares = smallest total of SQUARED misses. squaring punishes the big ones
  - one wild batch out → slope drops by a third. so look at the dots before the line
  - intercept −9 % at zero degrees. nonsense. do not read the line where there is no data
  - slope ≠ what happens if I turn the dial. hot batches might be the rushed ones
  - residuals: plot them. a curve hides in there
  - assignment 3: one x, one y, one chart
Key_Takeaways: |-
  1. The [[📐 Least-squares line]] is the one line that makes the squared misses as small as possible. That is all *best fit* means.
  2. The **slope** is the average change in y for one more unit of x, *across these cases*. It is not what happens if you turn the dial.
  3. Look at the **residuals**. A line through a curve has a slope and an r² and is still wrong.
  4. Never read the line outside the range of the data that made it.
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
  - text: "Write [[📐 Least-squares line]]: slope, intercept, and what the slope does not mean"
    completed: true
  - text: "Choose a dataset for [[📌 Statistics II - Assignment 3 - A regression you can explain]]"
    completed: true
  - text: "Start [[📌 Statistics II - Reading response - What a p-value is not]]"
    completed: true
  - text: Check the residual chart before believing any line again
    completed: false
syl-icon: 📐
created: 2025-09-23
updated: 2025-12-06
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Given on Tuesday 23 September 2025.*
>
> ## Fitting a line to something real
>
> Hale's data: oven temperature and breakage for forty batches.
>
> Fitted line:
>
> **breakage % = −9.0 + 0.08 × temperature**
>
> - At 190 degrees: 6.2 %
> - At 200 degrees: 7.0 %
> - Ten degrees hotter goes with 0.8 points more breakage
>
> ## What least squares does
>
> For each batch, the miss is actual minus predicted. Square the misses, add them, and choose the line that makes the total smallest. Squaring means one wild batch pulls the line hard. He removed one batch and the slope dropped by a third.
>
> ## What it does not say
>
> - At 0 degrees breakage is *minus nine percent*. The intercept is where the line happens to cross, not a fact about cold ovens.
> - It does not say cooling the oven will reduce breakage. Hot batches may be the rushed ones.
>
> ## Quiz
>
> Ten minutes on last week at the start. 8 of 10.
>
> > [!tip] For assignment 3
> > The brief is *a regression you can explain to a non-statistician*. So: one x, one y, one chart, and a sentence about what the slope is not.

```sylvics-view
EntityDashboardHero | {section: 1}
```
