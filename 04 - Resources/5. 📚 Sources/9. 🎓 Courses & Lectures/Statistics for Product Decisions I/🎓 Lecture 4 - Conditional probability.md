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
SRS_History: [2025-05-01, 2025-05-04, 2025-05-11, 2025-05-18]
Last_Review: 2025-05-18
Slides_PDF: "[[🎓 Lecture 4 - Conditional probability - Handout.pdf]]"
Quick_Jots: |-
  - 18:35. same metal detector as two weeks ago. good, I know this one
  - tree: what happens FIRST goes on the first branch
  - *given* = you are already standing on that branch
  - multiply along, add across
  - 0.00099 / 0.02097. he did it on the board without a calculator, show-off
  - **P(A given B) is not P(B given A)**. underline twice
  - expected value: probability × what it costs. scrap 300 vs ship 0.05 × 4,000
  - three hands for shipping. mine was not one of them and I could not say why
  - quiz: wrote 90. it was under 10. the table was IN MY BAG
Key_Takeaways: |-
  1. *P(flag given metal)* and *P(metal given flag)* are different questions with different answers. Most arguments about data are someone swapping them.
  2. A **tree** for the order things happen in, a **table** for checking the tree.
  3. [[📐 Expected value]] is probability times consequence, added up. It tells you the average over many goes, which is not the same as what to do once.
  4. 5 out of 10 on the quiz. The one I got wrong is the one I thought I understood.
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
  - text: "Redo the medical-test question from [[📌 Statistics I - Quiz 2 - Conditional probability]] as a tree"
    completed: true
  - text: "Watch the conditional probability lecture in [[00. Statistics for Product Decisions I Hub]]"
    completed: true
  - text: "Write [[📐 Expected value]] as a formula note"
    completed: true
  - text: Hand in problem set 1 and the reading response
    completed: true
syl-icon: 🌳
created: 2025-02-25
updated: 2025-05-18
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Trees and tables
>
> Same metal detector as lecture 3, drawn as a tree this time.
>
> - First branch: metal (0.001) or clean (0.999)
> - Second branch: flagged or not, *given* the first
> - Multiply along a branch, add across branches that end in the same place
>
> Flagged = 0.001 × 0.99 + 0.999 × 0.02 = 0.02097. Metal and flagged = 0.00099. Divide: **4.7 %**, same as the table. Understood a probability tree for the first time in my life, at 19:20 on a Tuesday.
>
> ## Expected value
>
> A batch looks borderline. Two choices:
>
> - Scrap it: lose 300 euros for certain
> - Ship it: 5 % chance of a return costing 4,000
>
> Expected cost of shipping is 0.05 × 4,000 = **200**. Cheaper on average. Hale asked who would ship. Three hands. *On average* is a comfort to the factory and none at all to the customer who opens that box.
>
> ## The quiz
>
> Medical test question. I wrote 90 %. The answer was under 10. I had the table from two weeks ago in my bag.
>
> > [!note]
> > When Hale goes too fast: [[00. Statistics for Product Decisions I Hub]], same topic, pause button.

```sylvics-view
EntityDashboardHero | {section: 1}
```
