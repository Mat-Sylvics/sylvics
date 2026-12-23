---
ContentType: Media
Type: Book
Author: Eliyahu M. Goldratt and Jeff Cox
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/The Goal Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2025-01-27
Date_finished: 2025-02-21
Genre:
  - Fiction
  - Business
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/The_Goal_(novel)
  - title: Publisher page
    url: https://northriverpress.com/the-goal-30th-anniversary-edition/
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: "[[♦️ Systems thinking]]"
Tags:
  - operations
  - systems
Quick_Jots: |-
  - A business novel. I know. Priya said *bottleneck* in three meetings running and then left her copy on my desk.
  - As fiction it is clunky: the marriage subplot exists so that the hero has somewhere to be late to.
  - As an idea it is exact, and the hike with the scouts is the best explanation of a queue I have read.
  - Read through the worst three weeks of [[📂 Exceptions Inbox general availability]], twenty pages a night, which is either ideal timing or the opposite.
  - Finished on 21 February, the first evening I felt like a person again.
  - Lent by Priya Raman, staff engineer: her copy, her pencil marks, returned in March. It counts for [[🎯 Finish 16 books and keep notes on the ones that matter]] all the same, and it is the only book under [[♦️ Systems thinking]] with a plot.
  - No quoting a novel in copyright. The line pinned next to it is Emerson's [[💬 A foolish consistency is the hobgoblin]], which is what a utilisation target turns into. For the same shop floor described from the inside, see [[🏛️ Taiichi Ohno]] and [[🏛️ W. Edwards Deming]].
Core_Thesis: A plant has one goal, and every local measure that is not that goal can work against it. Output is set by the **slowest resource**, the [[🧩 Bottleneck]]; an hour lost there is lost for the whole plant, and an hour saved anywhere else is a mirage. So find the constraint, protect it, and make everything else march to its pace.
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
Pages_Read: 384
Total_Pages: 384
Quotes_list:
  - "[[💬 A foolish consistency is the hobgoblin]]"
Concepts_list:
  - "[[🧩 Bottleneck]]"
Lit_Notes_list:
  - "[[📖 Goldratt on bottlenecks]]"
  - "[[📖 Goldratt on local optima]]"
Perm_Notes_list:
  - "[[💎 A bottleneck sets the pace for everything upstream of it]]"
  - "[[💎 Local efficiency can lower the output of the whole]]"
Related_Figures_list:
  - "[[🏛️ Taiichi Ohno]]"
  - "[[🏛️ W. Edwards Deming]]"
syl-icon: 🏭
Dashboard_Prefix: BOOK
created: 2025-01-27
updated: 2025-03-02
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Ask *where is the work waiting* before asking who is idle. In February it was waiting at QA, and I had been feeding design.
> - Stop praising busy. A team at full utilisation is a team with a hidden queue.
> - One constraint at a time. When it moves, go and find it again.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The plant and the three measures
> - Alex Rogo has three months to save his plant. His old physics teacher, Jonah, answers every question with another one and reduces the accounts to three numbers: throughput, inventory, operational expense.
>
> ### The hike
> - A line of scouts spreads out behind the slowest boy, Herbie. Put Herbie at the front, lighten his pack, and the whole troop arrives sooner. Then the dice game with matchsticks, which shows that **dependent steps plus variation** never average out the way the plan assumes.
> - My notes: [[📖 Goldratt on bottlenecks]].
>
> ### The machine and the furnace
> - Two real bottlenecks on the floor. Inspect *before* them, never let them wait for lunch, and stop running everything else flat out just to look efficient.
> - That last part became [[📖 Goldratt on local optima]], written the week after the slip.
>
> ### After the constraint moves
> - The later chapters turn it into a repeatable procedure, which I keep as [[🧭 Five focusing steps]]. The book loses pace here; the idea does not.

```sylvics-view
EntityDashboardHero | {section: 2}
```
