---
sylvics-fullscreen: true
sylvics-up: "[[00. Statistics for Product Decisions II Hub]]"
Dashboard_Theme: Lecture
Course: "[[00. Statistics for Product Decisions II Hub]]"
Lecture_Status: 🌟 Mastered
Mastery: 🦅 Adept
SRS_Ease: 2.5
SRS_Interval: 0
SRS_History: [2025-10-22, 2025-10-26, 2025-11-02, 2025-11-16, 2025-12-07]
Last_Review: 2025-12-07
Slides_PDF: "[[🎓 Lecture 14 - Updating beliefs with Bayes - Handout.pdf]]"
Quick_Jots: |-
  - back. two weeks missed: Hamburg, then the cold. Rasmus's notes for week 4 are in my inbox, unread
  - Hale: *you were ill, Bayes was not, sit down*
  - [[🔤 Prior]] = what you believed before. likelihood = how well each story explains the data. posterior = what you believe after
  - it is the metal detector from February. THE SAME SUM. I got it wrong then
  - odds form is easier: prior odds × likelihood ratio = posterior odds
  - evidence does not replace the prior. it *moves* it
  - two people with different priors can see the same data and still disagree, correctly
  - still coughing. Adaeze passed me a lozenge without looking up
Key_Takeaways: |-
  1. [[📐 Bayes' rule]]: **posterior is proportional to prior times likelihood**. Start from what was plausible, then weigh how well each explanation fits what you saw.
  2. In odds: multiply the prior odds by the likelihood ratio. One multiplication, no table.
  3. A [[🔤 Prior]] is not a prejudice. It is the base rate from lecture 3 with a new name and permission to be updated.
  4. Strong evidence about a rare thing still leaves it unlikely. A second independent piece of evidence changes that fast.
  5. The picture is a square cut into strips. After the video it stayed.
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
  - text: "Watch [[🎬 Bayes theorem, the geometry of changing beliefs]] tonight while this is warm"
    completed: true
  - text: "Write [[🔤 Prior]] in one sentence"
    completed: true
  - text: "Redo the February metal detector with [[📐 Bayes' rule]] in odds form"
    completed: true
  - text: Process the week 4 notes from Rasmus
    completed: false
  - text: Ask Hana what to watch next
    completed: true
syl-icon: 🧮
created: 2025-10-21
updated: 2025-12-07
demo: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic Neon Classroom.png
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The rule
>
> $$P(H \mid D) = \frac{P(D \mid H)\,P(H)}{P(D)}$$
>
> Full note: [[📐 Bayes' rule]].
>
> ## Odds form, which is the one I will actually use
>
> **posterior odds = prior odds × likelihood ratio**
>
> ## The metal detector, third time
>
> - Prior odds of metal: 1 to 999
> - Likelihood ratio of a beep: 0.99 / 0.02 = **49.5**
> - Posterior odds: 49.5 to 999, which is **4.7 %**
>
> Same answer as the table in lecture 3 and the tree in lecture 4, in two lines.
>
> ## Now beep it again
>
> Send the flagged packet through a second, independent detector. It beeps.
>
> - New prior odds: 49.5 to 999
> - Times 49.5 again: about 2,450 to 999
> - **71 %**
>
> One beep: almost certainly fine. Two beeps: probably metal. Nothing about the detector changed. The prior did.
>
> ## The picture
>
> Watched [[🎬 Bayes theorem, the geometry of changing beliefs]] at home afterwards. A square: width is the prior, height is how often each story produces the evidence. The posterior is one shaded strip as a share of all the shading. I have understood this rule four separate times this year and this is the first time it was still there in the morning.
>
> ## At work
>
> Every product bet has a prior, usually unspoken and usually 90 %. Goes into [[🔭 Bayesian thinking for product bets]].
>
> > [!question] Still open
> > What is an honest prior for *this feature will move the metric*? I suspect it is nearer one in five.
>
> ## Questions for the instructor
>
> - Where does the prior come from when there is no factory history to count?
> - If two of us start from different priors, how much data until we agree?
>
> *Asked the first. Answer: next week, and bring a prior you are embarrassed by.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
