---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🟠 Studying
Mastery: 🐥 Apprentice
SRS_Ease: 2.5
SRS_Interval: 28
SRS_Next_Review: 2025-07-06
SRS_History: [2025-05-14, 2025-05-18, 2025-05-25, 2025-06-08]
Last_Review: 2025-06-08
Slides_PDF: "[[🎓 Lecture 10 - Power, sample size and stopping early - Handout.pdf]]"
Quick_Jots: |-
  - handed assignment 2 in at the door. a day late. he took it without comment
  - two ways to be wrong: cry wolf / sleep through the wolf
  - power = 1 − sleeping. 80 % is the usual ask and almost nobody checks
  - n ≈ 16 p(1−p) / δ². per GROUP
  - halve the effect you want to see → four times the sample. ouch
  - day vs night shifts: needed ~4,000 each, had 2,000. so lecture 7 was a coin toss all along
  - peeking: only if you planned the peeks
  - no class for me next week (Lisbon). this is the last new material
Key_Takeaways: |-
  1. [[🔤 Statistical power]] is the chance of *seeing* an effect that is really there. Low power means a real improvement will usually look like nothing.
  2. Sample size depends on three things: how variable the outcome is, how small an effect you care about, and how sure you want to be. Halve the effect, **quadruple** the sample.
  3. Stopping early because it looks good inflates false wins. Stopping early because it looks bad wastes true ones.
  4. Last new material. From here it is revision, and the assignment I handed in a day late tonight.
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
  - text: "Write [[🔤 Statistical power]]"
    completed: true
  - text: "Add the rule of thumb to [[📐 Sample size for comparing two proportions]] with the triage example"
    completed: true
  - text: Go back to lecture 7 and work out how many packets the shift comparison needed
    completed: true
  - text: "Start revision for the final: one lecture a day from the 27th"
    completed: true
syl-icon: 🔋
created: 2025-05-13
updated: 2025-06-08
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Power
>
> A test can fail in two directions. It can cry wolf (false positive, held at 5 % by convention). It can also **sleep through the wolf**. Power is one minus that second error, and nobody sets it by convention, so it is usually terrible.
>
> ## How many do I need
>
> Rule of thumb for comparing two proportions at 80 % power:
>
> $$n \approx \frac{16 \, p(1-p)}{\delta^2} \quad \text{per group}$$
>
> Full version in [[📐 Sample size for comparing two proportions]].
>
> ## Lecture 7, revisited
>
> Day against night: baseline 6 % broken, and a 1.5 point difference would matter.
>
> n ≈ 16 × 0.06 × 0.94 / 0.015² ≈ **4,000 packets per shift**.
>
> They had 2,000. So the comparison had about a coin's chance of detecting a real 1.5 point gap. The interval that *just* included zero was not weak evidence of no difference. It was an underpowered study behaving exactly as designed.
>
> ## Stopping early
>
> Allowed only if planned: decide in advance when you will look and spend your 5 % across the looks. Unplanned looking is lecture 9's first trap.
>
> > [!note]
> > Handed in assignment 2 at the door, a day late. Missing next week for Lisbon, and for once without a pang.

```sylvics-view
EntityDashboardHero | {section: 1}
```
