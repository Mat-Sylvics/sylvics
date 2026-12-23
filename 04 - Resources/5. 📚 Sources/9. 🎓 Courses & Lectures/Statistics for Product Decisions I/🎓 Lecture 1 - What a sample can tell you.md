---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🌟 Mastered
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 0
SRS_History: [2025-04-28, 2025-05-01, 2025-05-04]
Last_Review: 2025-05-04
Slides_PDF: "[[🎓 Lecture 1 - What a sample can tell you - Handout.pdf]]"
Quick_Jots: |-
  - 18:32 room 2.14, radiator on full. Lecturer in a grey cardigan: [[Hale Winter]], *call me Hale*
  - thirty years as a statistician in a **biscuit factory**. all the data this term is biscuits
  - population = every packet the line makes. sample = the ones you weigh
  - you never see the population. *you see a tray*
  - a sample can be wrong in two ways: unlucky, or badly chosen. only one of those shrinks when you take more
  - the man next to me is [[Rasmus Kjær|Rasmus]], trainee actuary, already knows all this, is here for the certificate
Key_Takeaways: |-
  1. A **population** is the thing you want to know about. A **sample** is the part you can afford to look at.
  2. *Bigger* fixes bad luck. It does not fix a sample taken from the wrong place.
  3. One odd packet moves the mean and leaves the [[🔤 Median]] where it was. Hale will come back to this.
  4. I understood all of it, which will not last.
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
  - text: Buy a notebook that is only for this course
    completed: true
  - text: Rewrite tonight's notes from memory on Sunday before looking
    completed: true
  - text: Find one population and one sample in my own work and write them down
    completed: true
  - text: Read the first chapter of the course pack
    completed: true
syl-icon: 🍪
created: 2025-01-21
updated: 2025-05-04
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The factory
>
> Hale's old employer made digestives. One line, three shifts, about 18,000 packets a shift, each meant to weigh **400 g**. Nobody weighs 18,000 packets. Quality control weighed **50 per shift**.
>
> - Population: every packet that shift
> - Sample: the 50 on the tray
> - The question: is the line filling properly, yes or no, from 50 packets
>
> ## Two ways to be wrong
>
> | | What happened | Does a bigger sample help? |
> |---|---|---|
> | Sampling error | The 50 happened to be heavy ones | Yes |
> | Bias | All 50 came from the first ten minutes, before the oven settled | No. You get a very precise wrong answer |
>
> He told the story of a supervisor who always took the tray from the end of the shift *because that was when he had time*. Three months of beautiful numbers. The first hour of every shift was under weight.
>
> ## Mine
>
> - Population: every exception raised in the pilot
> - Sample: the ones I read on a Tuesday
> - Bias: I only read the ones somebody complained about
>
> > [!note] First night
> > Home at 21:40, dinner at 22:00. Tuesdays will need a plan.

```sylvics-view
EntityDashboardHero | {section: 1}
```
