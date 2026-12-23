---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions II Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions II Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 56
SRS_Next_Review: 2026-01-14
SRS_History: [2025-10-01, 2025-10-05, 2025-10-12, 2025-10-26, 2025-11-19]
Last_Review: 2025-11-19
Slides_PDF: "[[🎓 Lecture 13 - Confounding and what regression cannot tell you - Handout.pdf]]"
Quick_Jots: |-
  - guest essay went up this morning. spent the first ten minutes not listening
  - **confounder** = a third thing that moves both the cause you like and the effect you see
  - ice cream and drowning. everyone knows this one and everyone still does it
  - regression will give you a slope for anything. it has no idea what causes what
  - adding the confounder to the model can flip the sign of the slope
  - you can only adjust for what you measured
  - assignment 3 set tonight, due in two weeks
Key_Takeaways: |-
  1. A [[🔤 Confounder]] is connected to both the thing you are blaming and the thing you are measuring. Leave it out and its effect is credited to whatever is standing nearest.
  2. A regression slope is **a pattern in these rows**. Turning it into *because* needs an argument the software cannot make.
  3. Adjusting helps only for what you thought to record. The dangerous confounders are the ones not in the spreadsheet.
  4. Added 19 November: I did not reread this page before fitting the project model. See the last box.

  **Where this came back**

  - [[📌 Statistics II - Project - What predicts vessel delay at Greywater]]
  - [[🎓 Lecture 18 - Causal questions with observational data]]
  - [[🎓 Lecture 9 - A-B tests and their traps]]
  - [[Port Authority open vessel-delay data]]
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
  - text: "Write [[🔤 Confounder]] and [[🧩 Confounding]] as two separate notes: the word, then the idea"
    completed: true
  - text: List every variable in the port data that could be standing in for something else
    completed: false
  - text: Start assignment 3
    completed: true
  - text: Reread this page before fitting anything for the project
    completed: false
syl-icon: 🕸️
created: 2025-09-30
updated: 2025-11-19
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The night shift again
>
> In spring the night shift had more broken packets. Hale came back to it.
>
> - Night shift: 7.5 % broken
> - Day shift: 6.0 %
>
> What nobody had mentioned: the night shift mostly ran **line 2**, the old one.
>
> | | Line 1 (new) | Line 2 (old) |
> |---|---:|---:|
> | Day | 5.5 % | 8.0 % |
> | Night | 5.4 % | 8.1 % |
>
> Within each line, no difference between shifts. The whole gap was the line. The night team had been one meeting away from retraining for a machine's fault.
>
> ## How to spot one
>
> Ask of every variable: *what else is true of the rows where this is high?* See [[🧩 Confounding]].
>
> ## What regression can and cannot do
>
> - Can: hold a measured confounder fixed and show the slope that remains
> - Cannot: know which variables to hold fixed
> - Cannot: hold fixed something nobody wrote down
>
> ## Three ways out, best first
>
> 1. Randomise (spring, lecture 9)
> 2. Measure the confounder and adjust
> 3. Say plainly that you could do neither
>
> > [!warning] The warning I needed in November
> > Seven weeks after this lecture I fitted a model to the port delay data and was pleased with a variable that turned out to be mostly a stand-in for the time of year. Hana saw it in about four minutes. The list in the second action item above was never written. It would have had the season on it.

```sylvics-view
EntityDashboardHero | {section: 1}
```
