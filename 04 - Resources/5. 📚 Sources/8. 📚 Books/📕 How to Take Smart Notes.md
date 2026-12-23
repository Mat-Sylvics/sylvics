---
ContentType: Media
Type: Book
Author: Sönke Ahrens
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/How to Take Smart Notes Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2024-10-20
Date_finished: 2024-11-16
Genre:
  - Non-Fiction
  - Self-Help
Book_Status: 🗂️ Library
Web_Links:
  - title: Author page
    url: https://www.soenkeahrens.de/en/takesmartnotes
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: ""
Tags:
  - productivity
  - note-taking
Quick_Jots: |-
  - Read from 20 October to 16 November 2024, at the end of [[📂 Rebuild my notes system, attempt four]]. I filed this record in January from the notes I made then.
  - I bought it to improve system four. It ended system four.
  - The first half is the argument. The second half repeats it with studies attached, some of which I would now want to check.
  - What it changed is not a technique. It is the order: **writing first, notes in its service**.
  - Nothing quoted from the book itself. The line I keep beside it is four centuries older: [[💬 Reading maketh a full man]], where [[🏛️ Francis Bacon]] gets to the same conclusion about writing in the last clause of one sentence.
Core_Thesis: |-
  Writing is not what happens after the thinking; it is where the thinking is done. Notes are useful only if they are written in your own words, one idea each, and connected to other notes so that they can be found by what they are about. A pile of highlights is a record of having read. A set of linked claims is something you can write from.

  The tool hardly matters, which was the sentence I did not want to hear, and the reason for [[📜 Use this system for ninety days without changing it]].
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
Pages_Read: 176
Total_Pages: 176
Quotes_list:
  - "[[💬 Reading maketh a full man]]"
Concepts_list:
  - "[[🧩 Literature and permanent notes]]"
Lit_Notes_list:
  - "[[📖 Ahrens on notes that outlive projects]]"
Perm_Notes_list:
  - "[[💎 A system I keep rebuilding is a system I am not using]]"
  - "[[💎 A note is finished when it can be read without its source]]"
Related_Figures_list:
  - "[[🏛️ Francis Bacon]]"
syl-icon: 🗃️
Dashboard_Prefix: BOOK
created: 2025-01-04
updated: 2025-04-05
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - A literature note within a week of finishing, in my words, with the book closed. Or not at all.
> - A permanent note only when I can state a claim.
> - Stop sorting by topic. Ask what a note connects to.
> - No more building. The map of what I concluded is [[04. 🗃️ Notes & Writing]].

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The slip-box
> - Niklas Luhmann, a sociologist with two wooden cabinets of numbered slips and an absurd number of books to show for them. The cabinets are less interesting than the habit: he wrote every note as if for print.
>
> ### Three kinds of note
> - Fleeting notes are reminders and get thrown away. Literature notes say what a source says, briefly, in my words. Permanent notes say what *I* think and must stand without the source.
> - This distinction is the one the vault runs on: [[🧩 Literature and permanent notes]].
>
> ### Writing is the only thing that matters
> - If the notes are good, a draft is an arrangement of things already written. I did not believe this until March.
> - Rewritten from my 2024 notes as [[📖 Ahrens on notes that outlive projects]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
