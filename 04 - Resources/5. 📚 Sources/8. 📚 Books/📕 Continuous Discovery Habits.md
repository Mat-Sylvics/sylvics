---
ContentType: Media
Type: Book
Author: Teresa Torres
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Continuous Discovery Habits Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2025-09-01
Date_finished: 2025-09-13
Genre:
  - Non-Fiction
  - Business
Book_Status: 🗂️ Library
Web_Links:
  - title: Author page
    url: https://www.producttalk.org/continuous-discovery-habits-book/
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: "[[♦️ Product discovery]]"
Tags:
  - product
Quick_Jots: |-
  - Started on 1 September, the first day of block three and of Sam's new job title. Finished on Saturday the 13th. Twenty pages a night, in bed, which is the wrong place for a book with exercises in it.
  - Read on purpose: [[📂 Carrier Scorecards discovery]] opened on the 8th, and I wanted a method in my hands before the first interview and not after the fifth.
  - Plain, methodical, a little relentless. It is a manual, and it reads like one.
  - After Cagan in March, this is the *how*. He says discover continuously. She says: every week, a team of three, here is the diagram.
  - Book thirteen for [[🎯 Finish 16 books and keep notes on the ones that matter]].
  - A manual in copyright, so no lines from it. What I keep beside it is Seneca's [[💬 Lay hold of to-day's task]], which is the weekly-habit argument in one sentence, and [[🏛️ W. Edwards Deming]] for the idea that improvement is a routine and not a project.
Core_Thesis: "Discovery is not a phase before delivery. It is a **weekly habit** of the people building the product: talking to customers every week, in a small team of product, design and engineering, in pursuit of one outcome. The thing that keeps it honest is a picture, the [[🧩 Opportunity solution tree]], which runs from the outcome down through customer needs to possible solutions and the small tests that would tell you which to believe."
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
Pages_Read: 244
Total_Pages: 244
Quotes_list:
  - "[[💬 Lay hold of to-day's task]]"
Concepts_list:
  - "[[🧩 Opportunity solution tree]]"
Lit_Notes_list:
  - "[[📖 Torres on opportunity trees]]"
Perm_Notes_list:
  - "[[💎 An opportunity is a customer problem and not a feature in disguise]]"
  - "[[💎 Discovery is cheaper than delivery so do more of it]]"
Related_Figures_list:
  - "[[🏛️ W. Edwards Deming]]"
syl-icon: 🌳
Dashboard_Prefix: BOOK
created: 2025-09-01
updated: 2025-11-12
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Ask for the last time it happened, not for an opinion. *Tell me about the last carrier you stopped using* got twenty minutes from a dispatcher. *What would you want from a scorecard* got a shrug.
> - An opportunity has to survive three different solutions. If only one feature could answer it, it is that feature wearing a hat. See [[💎 An opportunity is a customer problem and not a feature in disguise]].
> - Compare several solutions at once. Deciding whether to build one thing is how I talked myself into the wizard in 2021, which is [[🕰️ The launch nobody used]].
> - Test the riskiest assumption with the smallest thing that could embarrass it.
> - One page per interview, same day: [[🧭 Interview snapshot]].
> - Where I used it: the tree went into [[☕ Baltrans design-partner kickoff]], became [[📝 Issue 46 - Opportunities are not features]], and is most of what I have practised under [[♦️ Product discovery]] this autumn.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Outcomes over outputs
> - Start from a number the team can move and the business cares about, not from a list of features with dates. I knew this. I had not been doing it since the reorganisation.
> 
> ### Mapping the opportunity space
> - Needs, pains and wishes, heard in interviews and arranged under the outcome. The tree is in [[📖 Torres on opportunity trees]], with my own first attempt for carrier scores drawn under it, and it has too many branches.
> 
> ### Interviewing for stories
> - Collect specific past behaviour. People are poor witnesses to their own habits and good narrators of last Tuesday. [[Rafael Quint|Rafael]] would approve.
> 
> ### Assumptions
> - Every solution rests on assumptions about desire, usability, feasibility and viability, and one more she adds about harm. Name them, pick the one that would sink you, test that first.
> 
> ### The weekly rhythm
> - The chapter I argued with. A customer conversation every single week is easy to write and hard to book when your customers are dispatchers on a night shift. I managed about two weeks in three through the autumn and am calling that continuous.

```sylvics-view
EntityDashboardHero | {section: 2}
```


