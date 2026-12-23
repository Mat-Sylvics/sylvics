---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🐥 Apprentice
SRS_Ease: 2.5
SRS_Interval: 56
SRS_Next_Review: 2025-08-03
SRS_History: [2025-05-01, 2025-05-04, 2025-05-11, 2025-05-25, 2025-06-08]
Last_Review: 2025-06-08
Slides_PDF: "[[🎓 Lecture 6 - Confidence intervals - Handout.pdf]]"
Quick_Jots: |-
  - 18:35 everybody else has last week's handout. I have a launch.
  - *standard error* used as if I knew it. Problem set 2 did cover it. Sort of.
  - interval = estimate ± (how many SEs) × SE
  - 1.96?? from the normal table. ask Rasmus for the 11 March notes
  - 95 % describes the **method**, not this one interval (Hale said it three times, slowly)
  - wider sample → narrower interval, but by a square root. *precision is expensive*
  - 20:10 lost the thread at the t-distribution. wrote down the word and nothing else
Key_Takeaways: |-
  1. An interval is a range of **plausible values for the true number**, not the spread of the data.
  2. The 95 % belongs to the procedure: do this every week and about 19 intervals in 20 will contain the truth. *This* one either does or does not.
  3. Halving the width costs four times the sample.
  4. I should not have missed last week.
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
  - text: Borrow Rasmus's notes from 11 March and copy the part on sampling distributions
    completed: true
  - text: "Rewrite [[🔤 Confidence interval]] with the sentence I used to say, crossed out"
    completed: true
  - text: "Work one interval by hand with [[📐 Confidence interval for a proportion]]"
    completed: true
  - text: Find out when the t-distribution matters and when I can ignore it
    completed: false
syl-icon: 📏
created: 2025-03-18
updated: 2025-06-08
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Where I came in
>
> Missed 11 March for the launch, so this one starts behind. The first twenty minutes assumed a picture I did not have: many samples, many means, a pile.
>
> ## What I did get
>
> - A point estimate is one draw from that pile.
> - The **standard error** is how wide the pile is.
> - An interval is the estimate with the pile's width drawn around it.
>
> For a proportion the recipe is in [[📐 Confidence interval for a proportion]].
>
> ## Worked example from the board
>
> - 400 parcels sampled, 60 late: 15 %
> - standard error about 1.8 points
> - 95 % interval: **11.5 % to 18.5 %**
>
> > [!question] Still open
> > The t-distribution: Hale drew a fatter bell and I wrote *fatter bell*. That is the entire note.
>
> ## What I will take to work
>
> A percentage without its interval is a rumour. See [[🔤 Confidence interval]].
>
> ## Questions for the instructor
>
> - If the sample is every delivery in one week, is it a sample at all?
> - When is 1.96 wrong enough to matter?
>
> *Asked the first one on 25 March. Answer: a sample of weeks, of size one.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
