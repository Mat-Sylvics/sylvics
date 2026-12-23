---
ContentType: Media
Type: Book
Author: David Spiegelhalter
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/The Art of Statistics Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: true
Date_started: 2025-05-27
Date_finished: 2025-06-13
Genre:
  - Non-Fiction
Book_Status: 🗂️ Library
Web_Links:
  - title: Publisher page
    url: https://www.penguin.co.uk/books/294857/the-art-of-statistics-by-spiegelhalter-david/9780241258767
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: "[[♦️ Statistics for decisions]]"
Tags:
  - statistics
  - decisions
Quick_Jots: |-
  - Started on Tuesday 27 May after the revision session, with a mock final of 70 in my bag and two weeks to go. Finished on Friday 13 June, three days **after** the exam, because the last chapters were not on the paper and I wanted them anyway.
  - The book that made [[📌 Statistics I - Final exam]] passable. It is on the further-reading list of [[00. Statistics for Product Decisions I Hub]], and I should have started with it. [[Hale Winter|Hale]] teaches the arithmetic. Spiegelhalter explains what the arithmetic is for.
  - Almost no formulas in the main text. Each chapter starts from a real question, and the glossary at the back is the one I now check before the lecture notes.
  - Read half of it at Mum's kitchen table in Averley over the first weekend of June, between visiting hours.
  - Two literature notes, which for me is a compliment. Book nine for [[🎯 Finish 16 books and keep notes on the ones that matter]].
  - The final came back at **74**.
  - The statisticians I was reading about in the same weeks have their own notes: [[🏛️ Florence Nightingale]], [[🏛️ Ronald Fisher]] and [[🏛️ John Snow]]. Nightingale's [[💬 It may seem a strange principle]] is the quote I file here, since the book itself is in copyright: counting as a way of not doing harm.
Core_Thesis: "Statistics is not a set of tests. It is a way of **getting from a question to an answer you can defend**, and most of the work happens before any calculation: what exactly is being asked, what was measured, and what the data cannot say. Every estimate comes with uncertainty, and the honest job is to show that uncertainty in a form the listener can use."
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
Pages_Read: 426
Total_Pages: 426
Quotes_list:
  - "[[💬 It may seem a strange principle]]"
Concepts_list:
  - "[[🧩 Regression to the mean]]"
  - "[[🧩 Confounding]]"
  - "[[🧩 Randomisation]]"
Lit_Notes_list:
  - "[[📖 Spiegelhalter on uncertainty]]"
  - "[[📖 Spiegelhalter on asking a question of data]]"
Perm_Notes_list:
  - "[[💎 An interval is more honest than a point]]"
  - "[[💎 Evidence persuades when it compares]]"
Related_Figures_list:
  - "[[🏛️ Florence Nightingale]]"
  - "[[🏛️ Ronald Fisher]]"
  - "[[🏛️ John Snow]]"
syl-icon: 📊
Dashboard_Prefix: BOOK
created: 2025-05-27
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - State the question in one sentence before opening the data. If I cannot, the analysis is a tour.
> - Report the range first and the middle second. This is [[💎 An interval is more honest than a point]], and it began as a slide on 8 May and became a habit after this book.
> - Say frequencies, not probabilities, when talking to Sales: *three in a hundred shipments*, not *a three percent rate*.
> - When a number surprises me, check how it was counted before asking why it moved.
> - For [[♦️ Statistics for decisions]]: this is the book I would start anyone on. I started with the lectures and it was the harder way round.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The cycle
> - Problem, plan, data, analysis, conclusion, and round again. He puts it before everything else, and so now do I. Notes: [[📖 Spiegelhalter on asking a question of data]].
>
> ### Summarising and communicating
> - The same hospital figures drawn several ways, each honest and each leaving a different impression. A good companion to [[🧭 Five questions to ask a chart]].
>
> ### What causes what
> - Why randomising is the only clean way to compare two treatments, and what to distrust when you cannot. See [[🧩 Randomisation]] and, later in the year, [[🧩 Confounding]], which [[Hana Kobayashi|Hana]] caught in my own project.
>
> ### How sure can we be
> - Resample the data you have, many times, and watch how much the answer wobbles. That is the bootstrap, and it was the first time a [[🔤 Confidence interval]] felt like a thing I could have invented, given a quiet afternoon. Notes: [[📖 Spiegelhalter on uncertainty]].
>
> ### Answering questions and claiming discoveries
> - Hypothesis tests told as a story of a suspicious pattern and the question of whether chance could have produced it. Read alongside [[🔬 The ASA Statement on p-Values]] in the week before the exam, and the two agree.
>
> ### Learning from experience
> - The Bayesian chapter. I understood it in June, forgot it in July, and met it again in the autumn module when Hale did [[📐 Bayes' rule]] with biscuits.
>
> ### How things go wrong, and how to do better
> - The closing chapters on bad practice and on what a trustworthy number looks like. The checklist of questions to ask about any statistical claim is pinned above my desk in the spare room.

```sylvics-view
EntityDashboardHero | {section: 2}
```
