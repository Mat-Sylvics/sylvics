---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🐥 Apprentice
SRS_Ease: 2.5
SRS_Interval: 28
SRS_Next_Review: 2025-06-22
SRS_History: [2025-05-04, 2025-05-11, 2025-05-18, 2025-05-25]
Last_Review: 2025-05-25
Slides_PDF: "[[🎓 Lecture 7 - Comparing two groups - Handout.pdf]]"
Quick_Jots: |-
  - mock midterm first, 45 minutes. 61. the sampling question again
  - then: two groups. is the difference real or is it two trays disagreeing
  - difference has its own standard error. you ADD the variances, even though you subtract the means
  - interval for the difference. if zero is inside, you have not shown much
  - **pooled variance** for means. he said *when the groups are similar enough* and moved on. similar enough to what
  - did not put my hand up
  - it is Greta's birthday. there was cake at four and I am still slightly sick
Key_Takeaways: |-
  1. To compare two groups, look at the **difference** and put an interval around *that*.
  2. The uncertainty of a difference is bigger than either group's own. Two wobbles, added.
  3. An interval that includes zero does not say *no effect*. It says *cannot tell from this*.
  4. I had a question and kept it. It is in the inbox now, which is not the same as asking.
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
  - text: "Go through [[📌 Statistics I - Mock midterm]] question by question"
    completed: true
  - text: "Ask Hale about pooled variance: [[✏️ Jot - ask Hale about pooled variance]]"
    completed: false
  - text: Write the exam-week routine
    completed: true
  - text: "Revise lectures 3 to 7 for [[📌 Statistics I - Midterm]]"
    completed: true
syl-icon: ⚖️
created: 2025-03-25
updated: 2025-05-25
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Day shift against night shift
>
> Broken packets, one month:
>
> - Day: 120 of 2,000, **6.0 %**
> - Night: 150 of 2,000, **7.5 %**
>
> Night looks worse by 1.5 points. The supervisor wants the night team retrained.
>
> ## Is 1.5 points anything?
>
> Standard error of the difference: about **0.79 points**.
>
> 95 % interval for the difference: 1.5 ± 1.55, so **from about −0.05 to +3.05 points**.
>
> Zero is just inside. Night might be three points worse. Night might be no different. Two thousand packets a shift was not enough to tell, and somebody was about to be retrained on it.
>
> ## Means instead of proportions
>
> Same logic for packet weights, except there is a choice about whether to *pool* the two groups' variances into one estimate. Hale: pool when the spreads are similar. Did not say how similar, or what goes wrong if they are not.
>
> > [!question] The one I did not ask
> > If I pool when I should not, is the interval too narrow or too wide? I wrote it on the tram instead: [[✏️ Jot - ask Hale about pooled variance]].
>
> ## Midterm in a week
>
> [[📌 Statistics I - Midterm]] is 1 April. Eight days, of which I have perhaps three evenings.

```sylvics-view
EntityDashboardHero | {section: 1}
```
