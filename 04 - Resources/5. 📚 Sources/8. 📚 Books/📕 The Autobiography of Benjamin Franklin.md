---
ContentType: Media
Type: Book
Author: Benjamin Franklin
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/The Autobiography of Benjamin Franklin Cover.jpg]]"
Rating: ⭐⭐⭐
Favorite: false
Date_started: 2025-05-26
Date_finished:
Genre:
  - Biography
  - Classic
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/The_Autobiography_of_Benjamin_Franklin
  - title: Standard Ebooks
    url: https://standardebooks.org/ebooks/benjamin-franklin/the-autobiography-of-benjamin-franklin
  - title: Project Gutenberg
    url: https://www.gutenberg.org/ebooks/20203
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: ⚪ Abandoned halfway
Linked_Skill: ""
Tags:
  - history
  - habits
Quick_Jots: |-
  - Started on 26 May, the Monday after Lisbon. **Abandoned on 21 June**, about halfway, in Mum's garden in Averley. No finish date, because there was no finish.
  - Three stars for the half I read. The young printer running away to Philadelphia is good company. The older man listing his civic improvements is a committee report.
  - I kept one part: the thirteen virtues and the little book of marks. Notes in [[📖 Franklin on the thirteen virtues]], and the three weeks I tried it myself are in [[🧪 Franklin's chart for one value a week]].
  - Permission to stop came from Bacon: [[💬 Some books are to be tasted]]. This one was tasted.
  - It does **not** count towards the sixteen. One abandoned book in a year is a healthier number than none. More about the man in [[🏛️ Benjamin Franklin]].
  - Two of his lines are kept as quote notes: [[💬 I conceiv'd the bold and arduous project]], from the part I read, and [[💬 Well done is better than well said]], which is from the almanack and **not** from this book. The note says so.
Core_Thesis: |-
  As far as I read: a life can be **worked on like a trade**. Franklin treats his own character the way a printer treats a forme of type, as something set by hand, proofed and corrected. He picks thirteen virtues, gives his attention to one a week, marks every lapse in a small ruled book and begins the course again when it ends. He never claims to have arrived, and says plainly that the attempt left him better and happier than he would otherwise have been.

  Half a thesis, because half a book is what I read. The mechanism is a [[🧩 Feedback loops|feedback loop]] kept in pencil, and my own conclusion about it is [[💎 A scorecard helps until it becomes the goal]].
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
Pages_Read: 104
Total_Pages: 208
Quotes_list:
  - "[[💬 I conceiv'd the bold and arduous project]]"
  - "[[💬 Well done is better than well said]]"
Concepts_list:
  - "[[🧩 Feedback loops]]"
Lit_Notes_list:
  - "[[📖 Franklin on the thirteen virtues]]"
Perm_Notes_list:
  - "[[💎 A scorecard helps until it becomes the goal]]"
Related_Figures_list:
  - "[[🏛️ Benjamin Franklin]]"
syl-icon: 🪁
Dashboard_Prefix: BOOK
created: 2025-05-26
updated: 2025-06-21
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Stop a book at the halfway mark if the second half is owed to nobody.
> - Write the note for the part that mattered, the same week, and say plainly that the rest was not read.
> - Leave the bookmark in. I may want the later parts when I am older and on a committee.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Part one
> - Written as a letter to his son: Boston, the apprenticeship, the runaway journey, the arrival in Philadelphia with almost no money. Lively and unembarrassed about his own mistakes, which he calls by a printer's word.
>
> ### Part two: the project
> - He lists thirteen virtues, gives each a week, and marks his faults in a small ruled book, four courses a year. Order defeats him, and he says so. The honest part is the admission that he never arrived and was better for trying.
>
> ### Where I stopped
> - Early in the third part, among the fire companies and the paving. I read the rest of the contents page and closed it.

```sylvics-view
EntityDashboardHero | {section: 2}
```
