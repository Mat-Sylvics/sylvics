---
ContentType: Media
Type: Book
Author: Donella H. Meadows, edited by Diana Wright
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Thinking in Systems Cover.jpg]]"
Rating: ⭐⭐⭐⭐⭐
Favorite: true
Date_started: 2025-01-02
Date_finished: 2025-01-24
Genre:
  - Non-Fiction
  - Business
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/Thinking_In_Systems:_A_Primer
  - title: Publisher page
    url: https://www.chelseagreen.com/product/thinking-in-systems/
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: "[[♦️ Systems thinking]]"
Tags:
  - systems
  - productivity
Quick_Jots: |-
  - Started on 2 January at the kitchen table, on purpose: I wanted the year to have a **vocabulary** before it had a plan.
  - A bathtub explains my backlog better than three years of roadmap tooling did.
  - She is kind about people and unsparing about structures. I would like to write like that.
  - The manuscript sat for years and came out after she died; [[🏛️ Donella Meadows]] never saw it as a book.
  - Counts as book one of sixteen for [[🎯 Finish 16 books and keep notes on the ones that matter]].
  - Nothing quoted from it; I paraphrase her and say so. The old line I keep beside the chapter on system traps is Nightingale's [[💬 It may seem a strange principle]]: the first duty of an intervention is not to make things worse.
Core_Thesis: |-
  A system is a set of things connected so that they produce their own pattern of behaviour over time. To understand it, look at the **stocks**, the **flows** that fill and drain them, the **feedback loops** that adjust the flows, and above all the **delays**. Most of what we blame on people or on events is the structure behaving exactly as it is built to behave.

  This is the book [[📂 Slack in the System - 2025 issues]] is named for in spirit, and the base of [[♦️ Systems thinking]]. Everything I concluded from it is on [[01. 🔁 Systems & Feedback]].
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
Pages_Read: 240
Total_Pages: 240
Quotes_list:
  - "[[💬 It may seem a strange principle]]"
Concepts_list:
  - "[[🧩 Stocks and flows]]"
  - "[[🧩 Feedback loops]]"
  - "[[🧩 Delays in feedback]]"
  - "[[🧩 Leverage points]]"
Lit_Notes_list:
  - "[[📖 Meadows on stocks, flows and delays]]"
  - "[[📖 Meadows on why systems surprise us]]"
Perm_Notes_list:
  - "[[💎 A backlog is a stock and only the outflow shrinks it]]"
  - "[[💎 Delays make a sensible reaction look like the wrong one]]"
  - "[[💎 The structure of a system explains more than the people in it]]"
Related_Figures_list:
  - "[[🏛️ Donella Meadows]]"
syl-icon: 🔁
Dashboard_Prefix: BOOK
created: 2025-01-02
updated: 2025-06-19
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Draw the stock before arguing about the flow. The backlog got its bathtub drawing in week two.
> - When a fix seems not to work, **ask how long the delay is** before adding a second fix on top.
> - In a retro, the first question is what the structure rewarded, and only then who did what.
> - Use her words in the newsletter and say whose they are.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### 1. The basics
> - Stocks change only through their flows, and they change slowly. That slowness is a buffer and a trap at once.
> - A feedback loop is a stock steering its own flow: balancing loops seek a level, reinforcing loops run away.
> - My notes: [[📖 Meadows on stocks, flows and delays]].
>
> ### 2. A brief visit to the systems zoo
> - The thermostat, the car dealer's inventory with its three delays. Shorten the wrong delay and the swings get *worse*. I read that page twice.
>
> ### 3. Why systems work so well
> - Resilience, self-organisation, hierarchy. The part I skimmed and should not have.
>
> ### 4. Why systems surprise us
> - Bounded rationality: each person acts sensibly on the little they can see. Read against my own team in [[📖 Meadows on why systems surprise us]].
>
> ### 5. System traps
> - Policy resistance, drift to low performance, seeking the wrong goal. I recognised a quarterly planning meeting in every one.
>
> ### 6 and 7. Leverage points, and living in a world of systems
> - Shorter versions of two essays I read straight afterwards: [[📰 Leverage Points - Places to Intervene in a System]] and [[📰 Dancing with Systems]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
