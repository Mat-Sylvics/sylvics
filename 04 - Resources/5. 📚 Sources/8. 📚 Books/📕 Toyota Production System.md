---
ContentType: Media
Type: Book
Author: Taiichi Ohno
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Toyota Production System Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2025-10-13
Date_finished: 2025-10-18
Genre:
  - Non-Fiction
  - Business
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/Toyota_Production_System
  - title: Publisher page
    url: https://www.routledge.com/Toyota-Production-System-Beyond-Large-Scale-Production/Ohno/p/book/9780915299140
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
  - Read in bed from Monday 13 October, signed off with the Hamburg cold, a hot water bottle and Pallet on my feet. Finished on Saturday the 18th.
  - Short, stubborn and repetitive in the way of a man who has explained the same thing on a factory floor for thirty years. Extremely quotable. Not quoted here.
  - He says overproduction is the worst of the wastes. I read that on a day when I had produced nothing at all and felt briefly virtuous.
  - First published in Japan in 1978; the English edition is from 1988. Some of the oil-crisis economics has dated. The method has not.
  - I had written an issue about pull in August from secondhand accounts. Reading the source afterwards was humbling in the ordinary way. The issue it did feed, [[📝 Issue 49 - Local heroes, global slowdowns]], was drafted from the same bed.
  - More on the man: [[🏛️ Taiichi Ohno]].
  - Book fourteen for [[🎯 Finish 16 books and keep notes on the ones that matter]].
  - The line that stands in for him here is Franklin's [[💬 Well done is better than well said]]: Ohno distrusted any improvement that had not been seen working on the floor. The other half of the quality story on my shelf is [[🏛️ W. Edwards Deming]].
Core_Thesis: "Make only what the next step has actually taken, when it has taken it. That is [[🧩 Pull systems]] in one line, and everything else in the book serves it: a signal card that travels back up the line, machines and people that **stop when something is wrong** so that the fault cannot be passed on, and a habit of asking why until the real cause appears. Efficiency measured one machine at a time is an illusion. Only the flow of the whole counts."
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
Pages_Read: 143
Total_Pages: 143
Quotes_list:
  - "[[💬 Well done is better than well said]]"
Concepts_list:
  - "[[🧩 Pull systems]]"
  - "[[🧩 Bottleneck]]"
Lit_Notes_list:
  - "[[📖 Ohno on waste and pull]]"
Perm_Notes_list:
  - "[[💎 Pull beats push when the downstream step knows more]]"
  - "[[💎 Local efficiency can lower the output of the whole]]"
  - "[[💎 An exception is information about the process and not a nuisance in it]]"
Related_Figures_list:
  - "[[🏛️ Taiichi Ohno]]"
  - "[[🏛️ W. Edwards Deming]]"
syl-icon: 🏭
Dashboard_Prefix: BOOK
created: 2025-10-13
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - For [[📂 Carrier Scorecards discovery]]: a score nobody asked for is overproduction. Find out which decision the dispatcher is trying to make and send the number that decision pulls, nothing more.
> - Stopping the line is a feature. An exception that halts a shipment is the system doing its job, and my job is to make the stop cheap and visible.
> - Ask why five times before writing the ticket. I usually stop at two, where the answer is still a person.
> - Level the work. A team that sprints and collapses has the same average as a steady one and a much worse week.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Starting from need
> - The system was built under scarcity: a small market, many models, little money. Mass production in the American style did not fit, so they started from the customer's order and worked backwards.
>
> ### The two pillars
> - Just-in-time, and what he calls automation with a human touch: a loom or a line that stops itself when a defect appears. I had known the first and had never properly met the second.
>
> ### The supermarket
> - The shelf is refilled with what was taken. He got the idea from reading about American supermarkets before he had seen one. Kept as [[💡 Ohno took the idea of pull from American supermarkets]], with the card system under [[🔤 Kanban]].
>
> ### Waste
> - Seven kinds, with overproduction first because it hides all the others under a comfortable pile of stock. Compare [[📖 Goldratt on local optima]], which reaches the same place by another road.
>
> ### On Ford
> - Respectful and argumentative at once. He thinks Ford's heirs kept the conveyor and lost the idea.
>
> My notes: [[📖 Ohno on waste and pull]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
