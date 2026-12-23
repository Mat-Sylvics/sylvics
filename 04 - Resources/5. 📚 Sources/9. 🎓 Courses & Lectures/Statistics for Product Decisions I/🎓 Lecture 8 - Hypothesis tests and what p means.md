---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🌟 Mastered
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 0
SRS_History: [2025-05-04, 2025-05-11, 2025-05-18, 2025-05-25]
Last_Review: 2025-05-25
Slides_PDF: "[[🎓 Lecture 8 - Hypothesis tests and what p means - Handout.pdf]]"
Quick_Jots: |-
  - 18:28. paper back at the door. 68. not now, think about it later
  - null = the boring assumption. nothing is going on
  - then ask: how odd is my data if the boring assumption is true?
  - 1.5 / 0.79 = 1.89 standard errors
  - p ≈ 0.06. *six times in a hundred by luck alone*
  - p is about the DATA given the null. not about the null given the data. (lecture 4 again, the swap)
  - 0.05: a habit that got promoted to a law
  - "not significant" ≠ "no difference"
  - reading list: the statisticians' statement on p-values
  - quiz next week
Key_Takeaways: |-
  1. A [[🔤 p-value]] answers one narrow question: **if there were truly no difference, how often would data at least this lopsided turn up?**
  2. It is *not* the probability that there is no difference. It is not the size of the effect. It is not the chance I am wrong.
  3. 0.05 is a habit, not a boundary in nature. 0.059 and 0.041 are the same evidence.
  4. Stayed for the lecture after getting a 68 at the door. That is the takeaway I am proudest of.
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
  - text: "Write [[🔤 p-value]]: what it is and the three things it is not"
    completed: true
  - text: "Read [[🔬 The ASA Statement on p-Values]]"
    completed: true
  - text: "Prepare for [[📌 Statistics I - Quiz 3 - Reading a p-value]] next week"
    completed: true
  - text: Find one sentence at work where someone says *significant* and check what they meant
    completed: true
syl-icon: ❓
created: 2025-04-08
updated: 2025-05-25
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Before the lecture
>
> Midterm back. **68.** Hale's line at the bottom: that I know more than this shows. Two points under my target, three weeks after a launch. I put the paper in my bag and stayed.
>
> ## The test, using last lecture's shifts
>
> - Start by assuming day and night are the same (the *null*)
> - Observed difference: 1.5 points, standard error 0.79
> - That is 1.89 standard errors from zero
> - If the shifts really were the same, a gap this big or bigger would appear about **6 times in 100**
>
> p ≈ 0.06. By the usual rule, *not significant*. By common sense, worth a second month of counting.
>
> ## What p is not
>
> | People say | What is true |
> |---|---|
> | There is a 6 % chance the shifts are the same | No. p assumes they are the same and asks about the data |
> | The effect is small | No. p mixes effect size and sample size together |
> | 94 % confident night is worse | No |
>
> The statisticians' own professional body had to publish a statement about this: [[🔬 The ASA Statement on p-Values]]. On the reading list. Six principles, I am told.
>
> > [!note]
> > Quiz next week. After today I would like one clean mark.

```sylvics-view
EntityDashboardHero | {section: 1}
```
