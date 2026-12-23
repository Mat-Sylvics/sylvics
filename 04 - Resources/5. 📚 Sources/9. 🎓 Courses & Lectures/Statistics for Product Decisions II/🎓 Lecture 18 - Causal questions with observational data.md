---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions II Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions II Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🐥 Apprentice
SRS_Ease: 2.5
SRS_Interval: 28
SRS_Next_Review: 2026-01-05
SRS_History: [2025-11-19, 2025-11-24, 2025-12-01, 2025-12-08]
Last_Review: 2025-12-08
Slides_PDF: "[[🎓 Lecture 18 - Causal questions with observational data - Handout.pdf]]"
Quick_Jots: |-
  - context: [[Hana Kobayashi]] rang at four. my best variable in the project is mostly the season. tonight's lecture is that mistake, as a topic
  - observational data = nobody randomised anything. which is nearly all data
  - draw the arrows FIRST. what causes what. then decide what to adjust for
  - adjust for common causes. do NOT adjust for common effects, it invents a link
  - natural experiments: something outside changed one group and not the other
  - Hale: *the data cannot tell you the arrows. you bring the arrows*
  - showed him the refit at the break. he nodded and asked what else changes with the season. there is always a smaller question
Key_Takeaways: |-
  1. Without randomisation, a causal claim rests on a **diagram of what causes what**, drawn from knowledge of the world and not from the data.
  2. Adjust for things that cause both. Leave alone things that are caused by both.
  3. A model can fit beautifully and be about the wrong thing. Fit is not truth.
  4. Show the work to someone who uses statistics for a living *before* the person who marks it.

  **Read with**

  - [[🎓 Lecture 13 - Confounding and what regression cannot tell you]]
  - [[🔤 Confounder]]
  - [[🧩 Confounding]]
  - [[00. Statistics for Product Decisions II Hub]]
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
  - text: Refit the project model with the season in it and rewrite the findings
    completed: true
  - text: Draw the arrows for the port delay data on one page and put it in the appendix
    completed: true
  - text: Thank Hana properly. Coffee is not enough
    completed: true
  - text: "Submit [[📌 Statistics II - Project - What predicts vessel delay at Greywater]] on the 25th"
    completed: true
  - text: Read ahead for the last session
    completed: false
syl-icon: 🧭
created: 2025-11-18
updated: 2025-12-08
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The evening Hana found the mistake
>
> Before the lecture, the facts. I sent [[Hana Kobayashi]] my project draft on Sunday. She rang this afternoon. The variable I was proudest of, the one with the handsome slope, was standing in for the time of year: it is high in the months when everything at the port is slow. Put the season in the model and most of its effect goes away.
>
> She found it before Hale did, and a week before submission. It was the season, obviously. It is always obvious afterwards.
>
> ## Then the lecture, which was about precisely this
>
> **Observational data** is data nobody arranged. To get from it to *because*:
>
> 1. Draw the arrows: every variable, and what you believe causes what.
> 2. Find the **common causes** of your x and your y. Adjust for those.
> 3. Find anything that is a **common effect**. Do not adjust for it.
> 4. Say what you could not measure.
>
> ## Common cause and common effect
>
> | | Picture | Adjust? |
> |---|---|---|
> | Confounder | season → x, season → delay | Yes |
> | Collider | x → inspected ← delay | **No.** Conditioning on it creates a link that is not there |
>
> His collider example: among biscuits *sent back by customers*, broken ones are less likely to be stale. Not because breaking keeps them fresh. Because either fault alone is enough to get a packet returned.
>
> ## Natural experiments
>
> When chance or an outside rule does the randomising for you. A terminal that changes a procedure on a fixed date is nearly one, if nothing else changed that week.
>
> ## What I changed in the project
>
> - The season added to the model
> - The handsome variable kept, reported with its much smaller slope
> - One page of arrows in the appendix
> - A paragraph titled *what this cannot show*
>
> All in [[📌 Statistics II - Project - What predicts vessel delay at Greywater]].
>
> > [!note]
> > Lecture 13 warned me about exactly this on 30 September, and I wrote down an action item to list the stand-in variables. The box next to it is still empty.

```sylvics-view
EntityDashboardHero | {section: 1}
```
