---
ContentType: Media
Type: Book
Author: William James
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/The Principles of Psychology, chapter IV - Habit Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2025-02-22
Date_finished: 2025-02-25
Genre:
  - Psychology
  - Classic
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/The_Principles_of_Psychology
  - title: Project Gutenberg
    url: https://www.gutenberg.org/ebooks/57628
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: ""
Tags:
  - habits
  - psychology
Quick_Jots: |-
  - One chapter of a very large book: two dozen pages, read on Saturday 22 February and again on the Tuesday, in the week after the launch slipped.
  - I had not walked for five days and wanted someone from 1890 to tell me off. [[🏛️ William James]] obliged.
  - He writes about habit as something laid down in the body, like a crease in paper. Sentimental in places, and then suddenly very hard.
  - I counted it towards [[🎯 Finish 16 books and keep notes on the ones that matter]] with a slightly bad conscience. It is a chapter. It did more than most books.
Core_Thesis: "Habit is the nervous system economising: what is done often gets done with less attention, which frees attention for everything else. So the practical task is to **make useful actions automatic as early and as firmly as possible**. He gives maxims for it: start with as much momentum as you can arrange, allow no exception until the habit is rooted, act on a resolution at the first chance, and keep the capacity for effort alive with a small unnecessary exertion every day."
Dashboard_Theme: Book
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cozy Magical Library.png
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Cover_Alignment: Right
Inherit_Blueprint: ""
sylvics-fullscreen: true
sylvics-up: "[[📕 0. Books Masterpage]]"
Header_Schema:
  - color: "#f59e0b"
    icon: 🚦
    label: Status
    key: Book_Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ Consuming
      - 🗂️ Library
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ✍️
    label: Author
    key: Author
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📚
    label: Genre
    key: Genre
    type: multi_select
    options:
      - Fiction
      - Non-Fiction
      - Sci-Fi
      - Dystopia
      - Romance
      - Classic
      - Fantasy
      - History
      - Biography
      - Self-Help
      - Philosophy
      - Psychology
      - Business
      - Cooking
    formula: ""
    folder: ""
    hideZero: false
  - color: "#f59e0b"
    icon: ⭐
    label: Rating
    key: Rating
    type: stars
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Topics
    key: Tags
    type: multi_select
    options:
      - cooking
      - decisions
      - english_literature
      - french_literature
      - habits
      - history
      - japanese_literature
      - logistics
      - money
      - note-taking
      - operations
      - philosophy
      - product
      - productivity
      - psychology
      - statistics
      - stoicism
      - systems
      - technology
      - writing
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏁
    label: Finished
    key: Date_finished
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎓
    label: Skill
    key: Linked_Skill
    type: folder_select
    options: []
    formula: ""
    folder: 02 - Planning/2. ♟️ Strategy/3. ♦️ Skills
    hideZero: true
  - color: "#e5e7eb"
    icon: ❤️
    label: Favorite
    key: Favorite
    type: favorite
    options: []
    formula: ""
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#f59e0b"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 📊
    label: READING PROGRESS
    key: ""
    type: reading_progress
    folder: ""
    options: []
    options2: []
    width: 66%
    hideZero: false
    allowCreate: false
  - color: "#f59e0b"
    icon: 🛠️
    label: PUT INTO PRACTICE
    key: Implementation_Status
    type: select
    folder: ""
    options:
      - 🔴 Pending
      - 🟡 Ongoing
      - 🟢 Applied
      - ⚪ Abandoned halfway
    options2: []
    width: 33%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🎯
    label: CORE THESIS
    key: Core_Thesis
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#f59e0b"
    icon: ⚡
    label: QUICK JOTS
    key: Quick_Jots
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#f59e0b"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 💬
    label: QUOTES
    key: Quotes_list
    type: link_list
    folder: 04 - Resources/4. 🧠 Micro-Knowledge/1. 💬 Quotes
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a quote
  - color: "#f59e0b"
    icon: 🧩
    label: KEY CONCEPTS
    key: Concepts_list
    type: link_list
    folder: 04 - Resources/4. 🧠 Micro-Knowledge/5. 🧩 Concepts
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a concept
  - color: "#f59e0b"
    icon: 📖
    label: LITERATURE NOTES
    key: Lit_Notes_list
    type: link_list
    folder: 05 - Literature
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a literature note
  - color: "#f59e0b"
    icon: 💎
    label: PERMANENT NOTES
    key: Perm_Notes_list
    type: link_list
    folder: 06 - Permanent
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a permanent note
  - color: "#f59e0b"
    icon: 🏛️
    label: RELATED FIGURES
    key: Related_Figures_list
    type: link_list
    folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/🏛️ Figures
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    addLabel: + Link a figure
  - color: "#f59e0b"
    icon: 🌐
    label: WEB LINKS
    key: Web_Links
    type: sylvics_web_links
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    notInText: true
  - color: "#f59e0b"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 💡
    label: TAKEAWAYS
    key: action_takeaway_canvas
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🔖
    label: CHAPTER NOTES
    key: chapter_breakdown_sec
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Pages_Read: 24
Total_Pages: 24
Quotes_list:
  - "[[💬 Habit is thus the enormous fly-wheel]]"
  - "[[💬 The great thing, then, in all]]"
  - "[[💬 Never suffer an exception to occur]]"
Concepts_list:
  - "[[🧩 Minimum viable habit]]"
Lit_Notes_list:
  - "[[📖 James on habit]]"
Perm_Notes_list:
  - "[[💎 A habit needs a fixed cue more than it needs motivation]]"
  - "[[💎 One missed day does not break a habit]]"
Related_Figures_list:
  - "[[🏛️ William James]]"
syl-icon: 🔁
Dashboard_Prefix: BOOK
created: 2025-02-22
updated: 2025-03-23
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Tie the walk to the front door, not to how I feel. This is [[🔹 Walk before screens]] as it now stands.
> - Arrange the start so that it is hard to back out: shoes by the door, phone in the hall.
> - I do **not** take his rule about exceptions. One miss is noise; the evidence is in [[🔬 How are habits formed - Modelling habit formation in the real world]].
> - Test it instead of believing it: [[🧪 Walk first, write second]] began on the Monday.
>
> **Who I would give it to**
>
> Caleb, who believes willpower is a character trait and teaches fifteen-year-olds on that basis. Sam, who is trying to write every morning and keeps negotiating with himself.
>
> It is free, it is short, and the prose does half the persuading. Skip the anatomy at the start if it drags.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The physical basis
> - Living tissue is plastic: it yields to use and keeps the shape. The science is of its day, but the picture has lasted.
>
> ### What habit does
> - It simplifies the movement and it removes the need to attend to it. He lists the miseries of the person for whom nothing is habitual and every cup of tea is a decision.
>
> ### The flywheel passage
> - Habit as the thing that keeps society, and each of us, in our grooves. Grand, conservative, and more than a little alarming. I keep the line, checked against the text, as a quote note.
>
> ### The maxims
> - The first two he credits to Alexander Bain; the others are his own. My notes, and my quarrel with the second maxim: [[📖 James on habit]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
