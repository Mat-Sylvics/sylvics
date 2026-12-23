---
ContentType: Media
Type: Book
Author: Arnold Bennett
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/How to Live on 24 Hours a Day Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: true
Date_started: 2025-01-03
Date_finished: 2025-01-05
Genre:
  - Self-Help
  - Classic
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/How_to_Live_on_24_Hours_a_Day
  - title: Project Gutenberg
    url: https://www.gutenberg.org/ebooks/2274
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: ""
Tags:
  - productivity
  - english_literature
Quick_Jots: |-
  - Two evenings, 3 and 5 January, on the sofa with the tree still up. The shortest book of the year and a favourite.
  - Bossy, dated, written for clerks who take the train to an office and feel their real life has not started. So: for me.
  - He is right about evenings and wrong about how much energy a person has left at eight.
  - He warns his own reader not to become a prig about it, which I did not expect from a self-improvement book of 1908.
  - It began life as a newspaper series: [[💡 Bennett's little book began as newspaper articles]]. That explains the chapter lengths and the hectoring.
  - Counts towards [[🎯 Finish 16 books and keep notes on the ones that matter]], small as it is, and it has turned up in [[📂 Slack in the System - 2025 issues]] more than once since.
  - *Begin with less than seems worth beginning with* is the whole of [[🧩 Minimum viable habit]], long before anyone called it that.
Core_Thesis: Everyone is issued the same twenty-four hours each morning and nobody can save or borrow any. The working day is not the day; treat the hours **from leaving the office to arriving at it again** as a day inside the day, and give some of them, regularly and without heroics, to something that uses the mind. Start small, expect to fail a little, and do not tell everyone about it.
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
Pages_Read: 92
Total_Pages: 92
Quotes_list:
  - "[[💬 You wake up in the morning, and lo]]"
  - "[[💬 The chief beauty about the constant]]"
Concepts_list:
  - "[[🧩 Minimum viable habit]]"
Lit_Notes_list:
  - "[[📖 Bennett on the evening hours]]"
Perm_Notes_list:
  - "[[💎 Evenings are the only hours nobody is paying for]]"
Related_Figures_list:
  - "[[🏛️ Arnold Bennett]]"
syl-icon: 🕰️
Dashboard_Prefix: BOOK
created: 2025-01-03
updated: 2025-01-12
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Three evenings a week, ninety minutes, for something of mine. The course took Tuesday; the newsletter has the other two.
> - The minimum version of [[🔹 Write 300 words]] is his idea in miniature: begin with less than seems worth beginning with.
> - Do not plan the reformed life on 1 January. Plan Tuesday.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The daily miracle
> - The purse of hours, refilled every morning, that nobody can take from you or advance you. He is funnier about money than about time.
>
> ### The cause of the trouble
> - The clerk thinks of ten to six as *the day* and the other sixteen hours as a margin round it. Turn that inside out.
>
> ### The evenings
> - Ninety minutes, three nights a week, and guard them. The chapter I copied passages from, since he is long out of copyright: [[📖 Bennett on the evening hours]].
>
> ### The morning half-hour and the commute
> - Think on the way to work instead of reading the paper. I tried it on the tram for a week and mostly looked at cranes.
>
> ### Dangers to avoid
> - Becoming a bore, becoming a slave to the programme, starting too large. This chapter is why I trust the others.

```sylvics-view
EntityDashboardHero | {section: 2}
```
