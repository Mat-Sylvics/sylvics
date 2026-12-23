---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🌟 Mastered
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 0
SRS_History: [2025-04-28, 2025-05-01, 2025-05-11]
Last_Review: 2025-05-11
Slides_PDF: "[[🎓 Lecture 2 - Describing data without lying - Handout.pdf]]"
Quick_Jots: |-
  - three questions for any pile of numbers: where is the **middle**, how **wide**, what **shape**
  - mean = balance point. median = the one in the middle of the queue
  - *an average on its own is a rumour* (Hale)
  - range is two numbers and both are the weird ones. use the middle half instead
  - skew: long tail to the right → mean gets dragged right, median stays
  - 20:05 he put on a talk: a Swedish doctor, bubbles moving across a chart, a whole room laughing at fertility data. [[🎬 The best stats you've ever seen]]
  - ten-minute quiz at the end. 8 of 10. lost two on quartiles
Key_Takeaways: |-
  1. Describe any dataset with **three things**: centre, spread, shape. One number is never a description.
  2. When the shape is lopsided, report the [[🔤 Median]] and the middle half. The mean is telling you about the tail.
  3. A picture of all the points beats any summary of them. Rosling's whole talk is that sentence, animated.
  4. Assignment 1 forbids an average on its own. Good.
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
  - text: Watch the Rosling talk again at home
    completed: true
  - text: "Write [[🔤 Median]] in my own words"
    completed: true
  - text: "Pick the dataset for [[📌 Statistics I - Assignment 1 - Describing a dataset]]"
    completed: true
  - text: "Find out what my own dashboards report: mean or median"
    completed: true
  - text: "Redo the two quartile questions from [[📌 Statistics I - Quiz 1 - Describing data]]"
    completed: false
syl-icon: 📦
created: 2025-01-28
updated: 2025-05-11
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Centre
>
> Ten packets off the tray, in grams:
>
> `398, 399, 400, 400, 401, 401, 402, 403, 404, 790`
>
> - **Mean:** 439.8 g
> - **Median:** 401 g
>
> The 790 is two packets stuck together. Nine packets are fine and the mean says the line is overfilling by a tenth. *The mean is honest about the total and useless about the typical packet.*
>
> ## Spread
>
> - Range: 398 to 790. Describes the accident.
> - Middle half (interquartile range): 400 to 403. Describes the line.
> - Standard deviation: roughly the typical distance from the mean. Inflated by the same accident.
>
> ## Shape
>
> Symmetric, skewed left, skewed right, two humps. Draw it before computing anything. Two humps usually means two populations wearing one label, such as two shifts.
>
> ## At work
>
> Time to resolve an exception is skewed hard to the right: most close quickly, a few sit for days. Our dashboard shows the mean. So the number moves when three ugly cases close and stays put when two hundred ordinary ones get faster. This is what [[Rafael Quint]] means by *show me Tuesday*, and I have been nodding at it for months without knowing why he was right.
>
> > [!tip] For the assignment
> > Median, middle half, one chart of every point. No mean without its neighbours.
>
> ## Questions for the instructor
>
> - If the mean and the median disagree, which do I put on a slide for people who will only read one number?
> - Is there ever a reason to prefer the range?
>
> *Asked the first at the break. His answer: put both and make them ask why they differ. That is the meeting.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
