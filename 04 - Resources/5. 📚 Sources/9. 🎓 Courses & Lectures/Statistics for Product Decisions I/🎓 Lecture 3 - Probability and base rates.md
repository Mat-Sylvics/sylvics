---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🐥 Apprentice
SRS_Ease: 2.5
SRS_Interval: 28
SRS_Next_Review: 2025-06-15
SRS_History: [2025-04-28, 2025-05-01, 2025-05-11, 2025-05-18]
Last_Review: 2025-05-18
Slides_PDF: "[[🎓 Lecture 3 - Probability and base rates - Handout.pdf]]"
Quick_Jots: |-
  - 18:31. the load test failed at a third of volume at 15:10. I am here anyway
  - probability = long-run share. not a feeling
  - **base rate** = how common the thing is before you look at any evidence
  - people throw the base rate away the moment they get a vivid detail (the 1974 paper, on the reading list)
  - metal detector example. write it ALL down, do not trust memory tonight
  - flagged ≠ contaminated. flagged mostly = fine
  - [[Rasmus Kjær|Rasmus]] pushed his notes across at 20:40 without saying anything. I had stopped writing
Key_Takeaways: |-
  1. Before asking *what does this evidence say*, ask **how often is this true anyway**. That is the [[🔤 Base rate]].
  2. A good test applied to a rare thing produces mostly false alarms. The arithmetic is not optional.
  3. Count in whole packets, not in percentages. The answer becomes obvious.
  4. Vivid detail is not evidence of frequency. It only feels like it.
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
  - text: "Read [[🔬 Judgment under Uncertainty - Heuristics and Biases]] for the reading response"
    completed: true
  - text: "Do [[📌 Statistics I - Problem set 1 - Probability and base rates]]"
    completed: true
  - text: "Write [[🔤 Base rate]] with one example from work"
    completed: true
  - text: Redo the metal detector sum on a day when I can think
    completed: true
syl-icon: 🎲
created: 2025-02-11
updated: 2025-05-18
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Read this first, later me
>
> I came to this lecture four hours after the load test failed, on Dad's birthday, and remember almost nothing of the room. In May I opened these notes for the spaced review expecting a blank page. They are **the best notes I took all spring**. I do not know what to do with that information.
>
> ## Probability as a long-run share
>
> Not a degree of worry. If the line makes a broken packet 6 times in 100 over a year, the probability is 0.06, whatever today felt like.
>
> ## The metal detector
>
> Every packet passes a detector before boxing.
>
> - 1 packet in 1,000 really contains metal
> - the detector catches 99 % of those
> - it also flags 2 % of clean packets
>
> It beeps. How likely is metal?
>
> Count **100,000 packets**:
>
> | | Flagged | Not flagged | Total |
> |---|---:|---:|---:|
> | Metal | 99 | 1 | 100 |
> | Clean | 1,998 | 97,902 | 99,900 |
> | Total | **2,097** | 97,903 | 100,000 |
>
> 99 out of 2,097 is **4.7 %**. Everyone in the room, me included, had said *about 99*.
>
> ## Why we get it wrong
>
> The reading for this week argues that people judge by resemblance: the beep *resembles* contamination, so we forget that contamination is rare. Paraphrased from the paper, not quoted.
>
> ## At work
>
> Every exception type has a base rate of fixing itself. If most late-pickup alerts resolve without anyone touching them, then an alert is weak evidence of a real problem, however red it is.
>
> > [!question] To check
> > Do we even know those base rates? I think nobody has counted.

```sylvics-view
EntityDashboardHero | {section: 1}
```
