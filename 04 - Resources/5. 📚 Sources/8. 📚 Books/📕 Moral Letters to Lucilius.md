---
ContentType: Media
Type: Book
Author: Seneca, translated by Richard M. Gummere
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Moral Letters to Lucilius Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2025-01-26
Date_finished:
Genre:
  - Philosophy
  - Classic
Book_Status: ⏳ Consuming
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/Epistulae_Morales_ad_Lucilium
  - title: Wikisource
    url: https://en.wikisource.org/wiki/Moral_letters_to_Lucilius
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟡 Ongoing
Linked_Skill: ""
Tags:
  - philosophy
  - stoicism
Quick_Jots: |-
  - One letter on Sunday mornings, since 26 January, in Gummere's old Loeb translation. Two on some Sundays, none on a few. **Letter 71 of 124** by December.
  - The progress bar counts letters, not pages. That is how I read it, so that is how I count it.
  - He is easier company than Marcus: he is writing to a friend, he shows off, he contradicts his own bank balance. [[🏛️ Seneca]] has the awkward facts.
  - Letter 1 did more for my calendar than any app.
  - Reading, not finished, and in no hurry.
  - Edition: Loeb Classical Library, three volumes, 1917 to 1925. Old enough to quote from freely, which is why the three quote notes exist.
  - Letter 1 is [[🧩 Stocks and flows]] before the vocabulary existed: time is a stock with no inflow, and he asks Lucilius to keep an eye on the outflow.
Core_Thesis: |-
  Philosophy is a daily practice for living, not a subject. The letters keep returning to a handful of things: **time is the one possession that is truly ours** and the one we give away most carelessly; most of what we dread never arrives in the form we dreaded; and a person should be able to look at their own day each evening without flinching.

  The first of these I keep as [[⚓ Time is the only thing I own]], and the reading sits on [[06. ⏳ Time, Money & Enough]].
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
Pages_Read: 71
Total_Pages: 124
Quotes_list:
  - "[[💬 While we are postponing, life speeds]]"
  - "[[💬 Lay hold of to-day's task]]"
  - "[[💬 There are more things, Lucilius, likely]]"
Concepts_list:
  - "[[🧩 Stocks and flows]]"
Lit_Notes_list:
  - "[[📖 Seneca on time as the only possession]]"
Perm_Notes_list:
  - "[[💎 Time is the only thing I own that cannot be earned back]]"
Related_Figures_list:
  - "[[🏛️ Seneca]]"
syl-icon: ✉️
Dashboard_Prefix: BOOK
created: 2025-01-26
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Sunday, one letter, coffee, before the money check. The order matters.
> - When someone asks for *a quick half hour*, price it as if it were money. It is worth more.
> - The evening questions at shutdown: [[🪷 Evening review in the Stoic manner]].
> - No skipping ahead to the famous ones.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Letter 1: on saving time
> - Time is taken from us, stolen from us, or simply slips away, and we are most wasteful of the one thing it would be right to be greedy about. Two pages. My notes, with Gummere's wording checked: [[📖 Seneca on time as the only possession]].
>
> ### Letter 2: on discursiveness in reading
> - Stay with a few authors and digest them. Read in January, by a woman with eleven books on the go.
>
> ### Letter 13: on groundless fears
> - We suffer more in imagination than in fact. Read the Sunday before the go or no-go, to no immediate effect.
>
> ### Letter 18: on festivals and fasting
> - Practise having less for a few days, so that the fear of it loses its teeth. I thought of the sabbatical budget the whole way through.
>
> ### Letters 50 to 71
> - Longer and more technical. The Sunday habit carried me through a stretch the reading alone would not have.

```sylvics-view
EntityDashboardHero | {section: 2}
```
