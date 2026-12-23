---
ContentType: Media
Type: Book
Author: Daniel Kahneman
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Thinking, Fast and Slow Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2025-02-10
Date_finished: 2025-12-14
Genre:
  - Non-Fiction
  - Psychology
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/Thinking,_Fast_and_Slow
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
  - Background reading for [[00. Statistics for Product Decisions I Hub]]. Hale said *dip into it*. I started on 10 February and finished on 14 December, which is a long dip.
  - Page reports from the journal, for the record: 61 in March, 140 by the midterm, 233 in Lisbon (it did not come to Lisbon), 402 in the cold week of October.
  - The first two parts are the ones I use. The last two I read with respect and from a distance.
  - Book sixteen of [[🎯 Finish 16 books and keep notes on the ones that matter]]. Pallet slept on it for most of the summer, which accounts for some of the ten months.
  - Ten months, for the record. The slowest book in the vault.
  - Read around it, not quoted from it: [[🏛️ Herbert A. Simon]] drew the limits of the reasoner a generation earlier, and Seneca had the fast system's habit of frightening itself written down in a letter, [[💬 There are more things, Lucilius, likely]].
Core_Thesis: We have a fast, automatic way of thinking that tells good stories, and a slow, effortful one that could check them and mostly does not. The fast one **substitutes an easy question for a hard one**, ignores how often things happen in general, and is confident in proportion to how coherent the story feels and not to how much evidence there is. Knowing this does not switch it off. It only tells you where to put the checklist.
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
Pages_Read: 499
Total_Pages: 499
Quotes_list:
  - "[[💬 There are more things, Lucilius, likely]]"
Concepts_list:
  - "[[🧩 Planning fallacy]]"
  - "[[🧩 The outside view]]"
  - "[[🧩 Regression to the mean]]"
  - "[[🧩 Base-rate neglect]]"
Lit_Notes_list:
  - "[[📖 Kahneman on two systems]]"
  - "[[📖 Kahneman on the planning fallacy]]"
Perm_Notes_list:
  - "[[💎 A number without its base rate is a story]]"
  - "[[💎 Extreme results drift back toward the average on their own]]"
  - "[[💎 My launch estimates ignore every launch I have seen]]"
Related_Figures_list:
  - "[[🏛️ Herbert A. Simon]]"
syl-icon: 🧠
Dashboard_Prefix: BOOK
created: 2025-02-10
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Before any estimate, write down the **reference class** first and my own figure second. This is the whole of [[🧩 Planning fallacy]] in one habit.
> - When a result is extreme, expect the next one to be duller, and do not credit whatever I did in between.
> - Distrust my confidence most when the story is tidy.
> - A pre-mortem before every launch. **Applied while I was still reading, not after finishing:** we ran one on 10 March, a month into the book, and it found two of the three things that went wrong. His chapter on it came twelve days after the launch and turned a lucky hour into a rule.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Part I: two systems
> - The cast of the book. Attention is a budget, and the lazy controller spends as little as it can.
> - In my words: [[📖 Kahneman on two systems]].
>
> ### Part II: heuristics and biases
> - Anchors, availability, the law of small numbers. The flight-instructor story is where **regression to the mean** finally landed for me.
> - The original paper is shorter and better: [[🔬 Judgment under Uncertainty - Heuristics and Biases]].
>
> ### Part III: overconfidence
> - The chapter on the outside view: a team writing a textbook asks an expert how long such projects take, hears the answer, and carries on with its own plan anyway. I read it twelve days after the launch.
> - In my words: [[📖 Kahneman on the planning fallacy]].
>
> ### Part IV: choices
> - Prospect theory for the general reader. I had already read [[🔬 Prospect Theory - An Analysis of Decision under Risk]] for the pricing workshop, so this went quickly.
>
> ### Part V: two selves
> - The self that lives a week and the self that remembers it disagree. I have no use for this yet, and I suspect I will.

```sylvics-view
EntityDashboardHero | {section: 2}
```
