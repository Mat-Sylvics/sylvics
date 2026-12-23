---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions I Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions I Hub]]"
Lecture_Status: 🌟 Mastered
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 0
SRS_History: [2025-05-04, 2025-05-11, 2025-05-18, 2025-06-01, 2025-06-08]
Last_Review: 2025-06-08
Slides_PDF: "[[🎓 Lecture 9 - A-B tests and their traps - Handout.pdf]]"
Quick_Jots: |-
  - *an experiment is the only time the data owes you an answer* (Hale, roughly)
  - randomise → the two groups differ only by chance and by the thing you did. that is the whole trick
  - he listed traps and I have personally met every one
  - **peeking**: checking daily and stopping when it looks good. I did this in 2021 with the onboarding wizard
  - what gets randomised matters: packets or shifts. for us: dispatchers or customers
  - novelty: people behave differently in week one of anything
  - quiz at the start: 9 of 10. fine. it is fine
  - our triage test went live this morning. I sized it last week. feeling smug and slightly ill
Key_Takeaways: |-
  1. [[🧩 Randomisation]] is what lets you say *because*. Without it you have two groups that were already different.
  2. Decide the **sample size and the stopping date before you start**, write them down, and do not look for a winner early.
  3. Randomise the unit that actually experiences the change. If dispatchers share a screen or a customer, they are not independent.
  4. One primary metric, chosen in advance. Twenty metrics will hand you one false win by luck alone.
  5. Report the result as an interval. *It worked* is not a result.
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
  - text: Check the triage test against tonight's list of traps
    completed: true
  - text: Write down the stopping date and tell Bao I am not allowed to move it
    completed: true
  - text: "Start [[📌 Statistics I - Assignment 2 - An A-B test from start to finish]] with the triage test as the case"
    completed: true
  - text: "Write [[🧩 Randomisation]] as a concept note"
    completed: true
  - text: Ask whether dispatchers in the two arms sit next to each other
    completed: true
syl-icon: 🧪
created: 2025-04-15
updated: 2025-06-08
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Why an experiment is different
>
> Everything so far this term has been *describing*. Tonight was *intervening*. If chance decides who gets the change, then nothing else can systematically differ between the groups: not skill, not shift, not mood. Any gap is the change or luck, and luck I can now put a number on.
>
> ## The traps, with my own record next to each
>
> | Trap | What it is | Have I done it |
> |---|---|---|
> | Peeking | Checking every day, stopping at the first good-looking gap | Yes, 2021 |
> | Underpowered | Too few to see the effect you care about | Probably, often |
> | Wrong unit | Randomising users when teams share work | Nearly, last week |
> | Many metrics | Testing twenty outcomes, reporting the one that moved | Watched it happen |
> | Novelty | Week one is not week six | Never checked |
> | Uneven split | Arms meant to be 50 / 50 come out 54 / 46: something is broken | Did not know to look |
> | Changing the question | Deciding what counted as success afterwards | Yes |
>
> ## Peeking, with numbers
>
> If there is truly no effect and I test once at the end, I will see a false win 5 times in 100. If I look every day for twenty days and stop at the first *significant* reading, it is more like **25 in 100**. Same data, same test, five times the lies. The only change is my impatience.
>
> ## The triage test
>
> Went live this morning: [[📌 Design the triage A-B test]] was the design, finished a day late on the 9th. Checked tonight against the table.
>
> - Unit: team, not dispatcher ✔ (changed after the break tonight, with one phone call to Bao)
> - One primary metric: time to first triage ✔
> - Stopping date written down ✔
> - Peeking: the dashboard exists and I have the link. This is the one to watch.
>
> ## For the assignment
>
> [[📌 Statistics I - Assignment 2 - An A-B test from start to finish]] wants a design, a sample size and a reading of the result. I will use this test and write it honestly, including the phone call.
>
> > [!tip] The most useful evening of the spring
> > Recognised every trap from work. Four years ago this lecture would have saved a quarter.
>
> ## Questions for the instructor
>
> - Our dispatchers work in teams of four on shared customers. Do I randomise the person or the team?
> - If the first week is all novelty, do I throw it away or keep it?
>
> *Asked both. First: the team, and accept that it costs sample size. Second: keep it, report it separately, and never throw away data after seeing it.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
