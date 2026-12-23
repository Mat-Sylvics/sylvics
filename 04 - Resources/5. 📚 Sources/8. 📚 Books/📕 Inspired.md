---
ContentType: Media
Type: Book
Author: Marty Cagan
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Inspired Cover.jpg]]"
Rating: ⭐⭐⭐
Favorite: false
Date_started: 2025-03-17
Date_finished: 2025-03-29
Genre:
  - Non-Fiction
  - Business
Book_Status: 🗂️ Library
Web_Links:
  - title: Publisher page
    url: https://www.svpg.com/books/inspired-how-to-create-tech-products-customers-love-2nd-edition/
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: "[[♦️ Product discovery]]"
Tags:
  - product
  - technology
Quick_Jots: |-
  - A re-read, second edition, started six days after the launch to check what I had skipped. Finished on 29 March, the day of the partial eclipse.
  - First read in 2019, when I underlined everything. This time I underlined four things.
  - It is a book of short chapters by a man who has seen every way a product team can be reduced to taking orders. Useful, and a little pleased with itself.
  - What I had skipped in [[📂 Exceptions Inbox general availability]]: I tested whether people *wanted* it and whether we could *build* it. I did not test hard enough whether it would survive our own Sales calendar.
  - The quote I keep with it is [[🏛️ Ada Lovelace]]'s, from 1843: [[💬 The Analytical Engine has no pretensions]]. A delivery team is in the engine's position. It will build whatever it is told to build, so somebody has to find out what is worth ordering.
  - The picture for doing that came six months later, from Torres: [[🧩 Opportunity solution tree]].
Core_Thesis: "The expensive mistakes are made before any code is written. A product team's first job is **discovery**: finding out cheaply whether an idea is valuable to customers, usable by them, feasible to build and viable for the business, and only then delivering it. Teams that are handed a list of features to ship are not doing product work at all, whatever their titles say."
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
Pages_Read: 368
Total_Pages: 368
Quotes_list:
  - "[[💬 The Analytical Engine has no pretensions]]"
Concepts_list:
  - "[[🧩 Opportunity solution tree]]"
Lit_Notes_list:
  - "[[📖 Cagan on product discovery]]"
Perm_Notes_list:
  - "[[💎 Discovery is cheaper than delivery so do more of it]]"
  - "[[💎 A finished small thing teaches more than an unfinished large one]]"
Related_Figures_list:
  - "[[🏛️ Ada Lovelace]]"
syl-icon: 💡
Dashboard_Prefix: BOOK
created: 2025-03-17
updated: 2025-09-14
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Name the four risks at the top of every one-page memo, with one line on how each was tested.
> - Viability is mine to check, not Sales's to mention late.
> - Prototype for learning, not for the demo.
> - Counted for [[🎯 Finish 16 books and keep notes on the ones that matter]]; the skill it feeds is [[♦️ Product discovery]].
>
> **After the re-read**
>
> - [x] Add the four risks to the memo template
> - [x] Ask Joachim for the Sales calendar before the next launch date is set
> - [ ] Lend the book to Sam with the discovery chapters marked

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The right people
> - The product manager, the designer and the engineers as one small team with a problem to solve, not three functions with a handover between them.
>
> ### The right product: discovery
> - The core of the book and the only part I made notes on this time: [[📖 Cagan on product discovery]].
> - The four risks. I can now recite them, which is not the same as checking them.
>
> ### The right process and culture
> - Roadmaps as lists of promised features against teams given outcomes. I read these chapters in March thinking of our own planning, and again in May when the reorganisation said *value streams*.

```sylvics-view
EntityDashboardHero | {section: 2}
```
