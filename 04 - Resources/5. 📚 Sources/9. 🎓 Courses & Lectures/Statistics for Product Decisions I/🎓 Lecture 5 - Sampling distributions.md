---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🐥 Apprentice
SRS_Ease: 2.5
SRS_Interval: 56
SRS_Next_Review: 2025-07-27
SRS_History: [2025-05-01, 2025-05-04, 2025-05-11, 2025-05-25, 2025-06-01]
Last_Review: 2025-06-01
Slides_PDF: "[[🎓 Lecture 5 - Sampling distributions - Handout.pdf]]"
Quick_Jots: |-
  - today's idea: the sample mean is itself a random thing. take another tray, get another mean
  - imagine ALL the trays you could have taken. their means make a pile
  - the pile is narrower than the packets. **much** narrower
  - width of the pile = [[🔤 Standard error]]. NOT standard deviation (I wrote SD four times and crossed it out four times)
  - SE = s / √n
  - 20:25 central limit something. the pile is bell-shaped even when the packets are not?? lost it here
  - 20:50 nodding. not following
Key_Takeaways: |-
  1. A statistic from a sample has its **own distribution**: the one you would see if you repeated the sampling many times.
  2. The [[🔤 Standard error]] is the spread of that distribution. Standard deviation describes packets. Standard error describes *means of trays*.
  3. It shrinks with the square root of the sample: four times the packets, half the wobble.
  4. Second attempt, 1 June: the simulation in problem set 2 is what did it. I had to *watch* the pile form.

  **Goes with**

  - [[📌 Statistics I - Midterm]]
  - [[🧪 Spaced review of lecture notes]]
  - [[A-B test sample size sheet]]
  - [[Statistics flashcard deck]]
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
  - text: "Do [[📌 Statistics I - Problem set 2 - Sampling distributions by simulation]] properly, not by pattern-matching"
    completed: true
  - text: "Write [[🔤 Standard error]] and stop calling it standard deviation"
    completed: true
  - text: "Work [[📐 Standard error of a proportion]] by hand once"
    completed: true
  - text: Second attempt at this whole lecture before the midterm
    completed: false
syl-icon: 🔔
created: 2025-03-04
updated: 2025-06-01
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The idea that took two attempts
>
> **First attempt, 4 March.** Followed until about 20:20. Phone experiment ended today and the launch is in a week, and I can see both facts in my handwriting.
>
> ## What a sampling distribution is
>
> Take a tray of 50, write down the mean. Put them back. Take another 50. Do it a thousand times. Chart the thousand means.
>
> - The packets vary by about 6 g (standard deviation)
> - The tray means vary by about **0.85 g**
>
> That second number is 6 / √50. It is the standard error.
>
> ## Why it matters
>
> One tray gives one mean. Without the pile I cannot say whether 401.3 g is *interesting*. With it: the mean wobbles by under a gram from tray to tray, so 401.3 is 1.5 wobbles from target. Unremarkable.
>
> ## For proportions
>
> Same idea, different formula: [[📐 Standard error of a proportion]].
>
> ## Second attempt, the weekend before the final
>
> This is the question that sank the midterm: I blanked on the words *standard error* with the formula sitting in my head. What fixed it was not rereading this page. It was building the pile myself in a spreadsheet, a thousand rows, and watching it narrow as I raised the tray size from 10 to 50 to 200.
>
> > [!warning] The trap I keep falling into
> > Standard deviation: how different the packets are. Standard error: how different my *answer* would be next time. If I say one and mean the other, the interval is wrong by a factor of seven.
>
> ## Questions for the instructor
>
> - Why is the pile bell-shaped when the packets are not?
> - How big does a tray have to be before that is true enough?
>
> *Never asked. Found the first answer myself in the simulation, the second is still a shrug: thirty, people say, as if it were a law.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
