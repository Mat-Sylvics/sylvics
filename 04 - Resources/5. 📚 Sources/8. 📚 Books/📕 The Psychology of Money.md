---
ContentType: Media
Type: Book
Author: Morgan Housel
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/The Psychology of Money Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2025-03-31
Date_finished: 2025-04-11
Genre:
  - Non-Fiction
  - Psychology
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/The_Psychology_of_Money
  - title: Publisher page
    url: https://www.harriman-house.com/authors/morgan-housel/the-psychology-of-money/9780857197689
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: ""
Tags:
  - money
  - decisions
Quick_Jots: |-
  - Started for ten minutes on 31 March, the night before the midterm, as a way of not revising. Finished on 11 April, the evening after the workshop at Brightwater.
  - Twenty short chapters that read like twenty essays, because the book grew out of one long online essay. Some repeat each other. Two of them I will remember.
  - Read with one question in my head: **how big does the sabbatical fund actually need to be**, and who decided the number. See [[🎯 Fill the sabbatical fund to 18,000 euros]].
  - He is not telling me what to buy, which is why I trusted him. The book is about behaviour and almost never about products.
  - Book six towards [[🎯 Finish 16 books and keep notes on the ones that matter]].
  - Read beside [[🏛️ Seneca]], a very rich man who wrote that the poor one is whoever craves more. His line about putting life off, [[💬 While we are postponing, life speeds]], is the case for the fund in a sentence, and it is the quote I file here in place of anything from a book in copyright.
Core_Thesis: "Doing well with money has little to do with how clever you are and a lot to do with how you behave, and behaviour is shaped by the particular slice of history you happened to live through. The skill that matters most is the least technical one: **deciding what enough is and getting the goalpost to stay where you put it**. After that, what money really buys is control over your own time."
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
Pages_Read: 256
Total_Pages: 256
Quotes_list:
  - "[[💬 While we are postponing, life speeds]]"
Concepts_list:
  - "[[🧩 Loss aversion]]"
Lit_Notes_list:
  - "[[📖 Housel on enough]]"
Perm_Notes_list:
  - "[[💎 Enough is a number I have to choose]]"
  - "[[💎 I fear a loss more than I want the same gain]]"
Related_Figures_list:
  - "[[🏛️ Seneca]]"
syl-icon: 💶
Dashboard_Prefix: BOOK
created: 2025-03-31
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Write the number down. *Eighteen thousand* was a round figure I had inherited from a spreadsheet in 2023; after this book it became a decision, with a date on it.
> - Stop comparing the fund with other people's. [[Jonas Reuter|Jonas]] wants a deposit, [[Anouk Visser|Anouk]] has share options, and neither fact changes what a year off costs me.
> - Keep the fund where I cannot see it move. Kittiwake has no card, and that is the feature.
> - Leave room for error: the cat's teeth and a dead laptop were not in any plan, and both happened.
> - The open half of the question is not arithmetic at all. It lives in [[❓ Sabbatical next year or the year after]].
> - What it fed: the value [[🧭 Enough]], the long sit in [[🕯️ How much is enough for a year off]], the arithmetic in [[📐 Savings rate]] and, in the end, [[📝 Issue 39 - Enough is a roadmap decision]].

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Nobody is crazy
> - People make money decisions from their own experience, which is a tiny and unrepresentative sample of how the world works. A person who grew up through inflation and a person who grew up through a boom are both being reasonable.
> - I read this as a statistics chapter in disguise. [[Hale Winter|Hale]] would call it a sampling problem.
>
> ### Never enough
> - The two cautionary tales are of men who were already rich and risked what they had and needed for what they did not have and did not need. The moral is not modesty. It is that **a moving target cannot be hit**.
> - My notes, written the next morning: [[📖 Housel on enough]]. The claim I kept is [[💎 Enough is a number I have to choose]].
>
> ### Getting it and keeping it
> - Getting money takes optimism and risk. Keeping it takes something closer to fear. Different skills, often different people.
>
> ### Freedom
> - The highest return on money is the ability to wake up and decide what the day is for. This is the whole case for a sabbatical in one chapter, and I underlined nothing because I do not underline, but I stopped reading for a while.
>
> ### Room for error
> - Plan on the plan not working. A margin is not pessimism, it is what lets you stay in the game long enough for the boring part to work.
>
> ### What I skimmed
> - The chapters on compounding and on market history. True, familiar, and not why I was there.

```sylvics-view
EntityDashboardHero | {section: 2}
```
