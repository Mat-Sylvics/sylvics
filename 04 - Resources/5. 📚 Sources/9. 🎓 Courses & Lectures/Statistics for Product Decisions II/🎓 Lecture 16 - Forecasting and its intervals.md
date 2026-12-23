---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions II Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions II Hub]]"
Lecture_Status: 🌟 Mastered
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 0
SRS_History: [2025-11-05, 2025-11-12, 2025-11-19, 2025-12-04, 2025-12-07]
Last_Review: 2025-12-07
Slides_PDF: "[[🎓 Lecture 16 - Forecasting and its intervals - Handout.pdf]]"
Quick_Jots: |-
  - a forecast is a prediction **plus** how wrong it usually is. without the second half it is a wish
  - TWO intervals and I have been mixing them up all year
  - confidence interval: where the *average* is
  - prediction interval: where the *next one* will land. always wider
  - more data narrows the first. it does not narrow the second below the noise in the thing itself
  - further from the middle of your data → both get wider. the line pivots
  - finished cleaning the port data this afternoon, four days late. this lecture is about exactly what I do next
Key_Takeaways: |-
  1. A **confidence interval** is about the average. A **prediction interval** is about the next single case. The customer is always asking for the second.
  2. No amount of data makes one vessel, one batch or one delivery predictable beyond its own scatter.
  3. Forecasts get worse at the edges of what you have seen. Say so on the chart.
  4. This is [[💎 An interval is more honest than a point]] with the working shown.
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
  - text: "Put a prediction interval on every forecast in [[📌 Statistics II - Project - What predicts vessel delay at Greywater]]"
    completed: true
  - text: "Add the two-interval distinction to [[💎 An interval is more honest than a point]]"
    completed: true
  - text: Check which of the two our delivery estimates at work actually are
    completed: true
  - text: "Redraw the trumpet chart as a card for [[Statistics flashcard deck]]"
    completed: true
syl-icon: 🔮
created: 2025-11-04
updated: 2025-12-07
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Two intervals
>
> Back to oven temperature and breakage, the line from lecture 12. Residual scatter about **1.0 point**.
>
> At 195 degrees the line predicts 6.6 % breakage.
>
> | Question | Interval | Width |
> |---|---|---|
> | What is the *average* breakage of batches baked at 195? | 6.2 to 7.0 | narrow |
> | What will *tomorrow's batch* at 195 do? | **4.6 to 8.6** | five times wider |
>
> The first shrinks if we collect more batches. The second cannot shrink below about ± 2 points, because that is how much one batch differs from the next for reasons the oven dial knows nothing about.
>
> ## Why the difference matters
>
> A plant manager told *6.6 %* hears a promise. Told *between 4.6 and 8.6* she hears a forecast, and plans for 8.6.
>
> ## Edges
>
> The intervals flare at the ends of the data like the mouth of a trumpet. At 215 degrees, where there were two batches, the prediction interval was wider than the whole chart.
>
> ## For the project
>
> My model predicts delay for a vessel class. The honest output is not *arrives 5 hours late*. It is a range for one ship. Whoever reads it is scheduling one ship.
>
> > [!tip] One line for work
> > An estimated arrival time is a prediction, so it needs the wide interval. We have been showing the narrow one, or none.
>
> Two days later this became an issue of the newsletter, and by the end of the month it was the idea behind [[🔍 Show carrier scores as ranges, not ranks]].

```sylvics-view
EntityDashboardHero | {section: 1}
```
