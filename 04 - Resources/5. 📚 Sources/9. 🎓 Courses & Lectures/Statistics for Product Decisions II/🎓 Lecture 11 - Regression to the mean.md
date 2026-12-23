---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions II Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions II Hub]]"
Lecture_Status: 🌟 Mastered
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 0
SRS_History: [2025-09-17, 2025-09-21, 2025-09-28, 2025-10-12, 2025-11-12, 2025-11-30]
Last_Review: 2025-11-30
Slides_PDF: "[[🎓 Lecture 11 - Regression to the mean - Handout.pdf]]"
Quick_Jots: |-
  - same room, same radiator, same cardigan. Ezra has brought a cushion this term
  - opened with a short video: a teacher shooting free throws. [[📱 Statistics in a minute|Regression to the mean with free throws]]
  - best five shooters of round one get worse in round two. worst five get better. nobody coached anybody
  - *anything measured with luck in it will do this*
  - the worse the correlation between rounds, the harder the snap back
  - praise seems to fail, shouting seems to work. both are the average pulling
  - quiz on this next week
  - the finger was discharged on Friday. I can hold a pen without thinking about it
Key_Takeaways: |-
  1. An extreme result is partly skill and partly luck. Next time the skill stays and the luck is redrawn, so the result moves **toward the average**. That is [[🧩 Regression to the mean]].
  2. It happens with no cause at all. Before explaining an improvement, ask what it would have done untouched.
  3. The predicted distance from average shrinks by the correlation: *r* of 0.6 turns two standard deviations into 1.2.
  4. Whoever intervenes right after the worst week will always look like a genius.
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
  - text: "Write [[🧩 Regression to the mean]] with the carrier that had one bad month"
    completed: true
  - text: "Revise for [[📌 Statistics II - Quiz 1 - Regression to the mean]]"
    completed: true
  - text: Find a case at work where we rewarded or punished a result that was mostly luck
    completed: true
  - text: Buy the course pack for the autumn
    completed: true
syl-icon: 🏀
created: 2025-09-16
updated: 2025-11-30
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The free throws
>
> Twenty people, ten shots each, twice. Rank them after round one.
>
> - Top five in round one: average fell in round two
> - Bottom five in round one: average rose
> - Nobody practised in between
>
> If you had given the bottom five a pep talk, you would now believe in pep talks.
>
> ## Why
>
> Score = ability + luck. To come *top* you need both. Ability carries over. Luck does not. So the top group's second score is their ability plus *ordinary* luck, which is lower than what they had.
>
> ## How much
>
> $$\text{predicted } z_2 = r \times z_1$$
>
> Hale's ovens: weekly breakage correlates about 0.6 from one week to the next. An oven two standard deviations worse than average this week is predicted **1.2** worse next week. It improves by 40 % of the gap while the maintenance crew is still finding their tools.
>
> ## The factory story
>
> Management inspected the worst oven every Monday. It was better by Friday every time. Inspections were declared a success and continued for six years.
>
> ## At work
>
> A carrier has one terrible month. We call them. Next month is better. We conclude the call worked. I have been in that meeting.
>
> > [!note]
> > First evening of the autumn module. Good to be back in a room where the question has an answer.

```sylvics-view
EntityDashboardHero | {section: 1}
```
