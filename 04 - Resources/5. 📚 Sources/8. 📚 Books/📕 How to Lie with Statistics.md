---
ContentType: Media
Type: Book
Author: Darrell Huff
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/How to Lie with Statistics Cover.jpg]]"
Rating: ⭐⭐⭐
Favorite: false
Date_started: 2025-04-14
Date_finished: 2025-04-18
Genre:
  - Non-Fiction
  - Classic
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/How_to_Lie_with_Statistics
  - title: Publisher page
    url: https://wwnorton.com/books/How-to-Lie-with-Statistics/
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: "[[♦️ Statistics for decisions]]"
Tags:
  - statistics
Quick_Jots: |-
  - On [[Hale Winter|Hale]]'s reading list for [[00. Statistics for Product Decisions I Hub]], marked *optional but you will enjoy it*. Started the Monday after the workshop, finished on the 07:42 to Averley on Good Friday, somewhere past the second viaduct.
  - Funnier than I expected. The cartoons by Irving Geis do half the teaching.
  - Cruder than I remembered from university. The examples are 1954 through and through, a few of the jokes have not aged, and nothing in it is harder than a percentage.
  - Three stars, and I use it more than some of the fours.
  - One thing to hold against the author: in the 1960s he took the tobacco industry's money to cast doubt on the smoking statistics. The man who wrote the manual also used it.
  - The antidote to this book is [[🏛️ Florence Nightingale]], who drew charts in order to be believed *and* was right. Her [[💬 It may seem a strange principle]] is the quote I keep here: a count used to stop harm instead of to sell something.
Core_Thesis: Most statistical deception needs no false numbers. A biased sample, an average chosen for its flattery, a chart with the bottom cut off or a figure attached to the wrong claim will do the work, and the reader's own respect for numbers does the rest. The defence is a short set of **questions asked every time**.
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
Pages_Read: 142
Total_Pages: 142
Quotes_list:
  - "[[💬 It may seem a strange principle]]"
Concepts_list:
  - "[[🧩 Confounding]]"
Lit_Notes_list:
  - "[[📖 Huff on charts that lie]]"
Perm_Notes_list:
  - "[[💎 A chart is an argument and can be cross-examined]]"
Related_Figures_list:
  - "[[🏛️ Florence Nightingale]]"
syl-icon: 📉
Dashboard_Prefix: BOOK
created: 2025-04-14
updated: 2025-04-27
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - His last chapter gives five questions for talking back to a statistic. I rewrote them for product reviews as [[🧭 Five questions to ask a chart]], and the rewrite is what I actually use.
> - An average without a spread is a rumour. [[Rafael Quint|Rafael]]'s *show me Tuesday* is the same instinct with a forklift licence.
> - I have made a chart with a cut axis this year. It was in the pilot review, it was mine, and nobody asked.
> - Book seven for [[🎯 Finish 16 books and keep notes on the ones that matter]].
>
> **Before I present a chart**
>
> - [x] Does the vertical axis start at zero, and if not, do I say so on the slide
> - [x] Mean or median, and did I pick it before or after seeing which looked better
> - [x] What is the comparison: last quarter, the control group, or nothing
> - [x] How many customers are behind this bar
> - [x] Turn the list into a proper note: [[🧭 Five questions to ask a chart]]
> - [ ] Go back through the pilot review deck with the list and count my own offences

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The sample with the built-in bias
> - Who answered, and who did not. Every customer survey Halden has ever run is in this chapter.
>
> ### The well-chosen average
> - Mean, median and mode all get called *the average*, and the speaker chooses. See [[🔤 Median]].
>
> ### The little figures that are not there
> - The missing sample size, the missing range, the missing test of whether a difference is a difference at all.
>
> ### The gee-whiz graph
> - Cut the bottom off the axis and a rise of a tenth looks like a triumph. The chapter that became [[📖 Huff on charts that lie]] and then [[📝 Issue 38 - The chart that won the meeting]].
>
> ### Post hoc rides again
> - Two things moving together, and the leap to cause. Hale does this properly in the autumn. Huff does it with storks.
>
> ### How to talk back to a statistic
> - Who says so, how do they know, what is missing, did somebody change the subject, does it make sense. Worth the price of the book, which was four euros at the stall outside Folio.

```sylvics-view
EntityDashboardHero | {section: 2}
```
