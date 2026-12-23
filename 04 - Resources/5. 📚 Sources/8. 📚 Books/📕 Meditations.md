---
ContentType: Media
Type: Book
Author: Marcus Aurelius, translated by George Long
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Meditations Cover.jpg]]"
Rating: ⭐⭐⭐⭐⭐
Favorite: true
Date_started: 2025-01-01
Date_finished:
Genre:
  - Philosophy
  - Classic
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/Meditations
  - title: Standard Ebooks
    url: https://standardebooks.org/ebooks/marcus-aurelius/meditations/george-long
  - title: Project Gutenberg
    url: https://www.gutenberg.org/ebooks/15877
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
  - Not read so much as *kept open*. A few paragraphs most mornings since New Year's Day, after the walk and before the 300 words.
  - George Long's 1862 translation, thees and thous included. I tried a modern one in a shop and missed the stiffness.
  - He is not writing to me. [[💡 Marcus Aurelius wrote the Meditations in Greek, for himself]], and the title is not his.
  - He repeats himself, complains about getting up, and tells himself off. That is what a notebook is for. See [[🏛️ Marcus Aurelius]].
  - The progress bar shows where the bookmark is on this pass, in Book 8. It will never say finished, because it is not that kind of book.
  - Two paragraphs a morning is the [[🧩 Minimum viable habit]] version of reading philosophy, and the only version I have ever kept up.
Core_Thesis: |-
  You govern your judgments and your actions and nothing else. Most of what hurts is not the event but the opinion added to it, so the daily work is to **look at the thing plainly**, do what the moment asks of a reasonable and social creature, and remember how brief and small the whole business is.

  The working rule I took from it is [[⚓ The obstacle is part of the work]].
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
Pages_Read: 163
Total_Pages: 254
Quotes_list:
  - "[[💬 In the morning when thou risest]]"
  - "[[💬 Since it is possible that thou]]"
  - "[[💬 The universe is transformation life is]]"
  - "[[💬 The best way of avenging thyself]]"
  - "[[💬 No longer talk at all about]]"
Concepts_list:
  - "[[🧩 Minimum viable habit]]"
Lit_Notes_list:
  - "[[📖 Marcus Aurelius on the morning]]"
  - "[[📖 Marcus Aurelius on what is in my control]]"
Perm_Notes_list:
  - "[[💎 The first hour of the day decides who owns the rest]]"
  - "[[💎 I can listen to a system but I cannot control it]]"
  - "[[💎 The obstacle in front of the work is part of the work]]"
Related_Figures_list:
  - "[[🏛️ Marcus Aurelius]]"
syl-icon: 🏛️
Dashboard_Prefix: BOOK
created: 2025-01-01
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Read *before* opening anything with a screen. Two paragraphs are enough.
> - When annoyed, describe the event without adjectives, then decide.
> - On a bad Sunday, walk up Castle Mound and do [[🪷 The view from above]] with the actual docks below.
> - Do not finish it. Start again from wherever the bookmark is.
>
> **Who I would give it to**
>
> Anyone who thinks Stoicism means not feeling things. He feels everything, and writes it down so as not to act on all of it.
>
> I gave Jonas a copy in 2023 and he has read Book 1, which he says is the only one an architect needs. I would **not** give it to someone in the middle of something terrible. It is a book for ordinary irritation, read daily, in small amounts.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Book 1
> - A list of debts: what he learned from whom. No argument at all, only thanks. I did not expect that from an emperor.
>
> ### Book 2
> - Begin the day expecting meddling and ungrateful people, and decide in advance not to be injured by them. Headed, in the old editions, as written among the Quadi: on campaign, in a tent.
>
> ### Book 4
> - The retreat is inside you. Useful in open-plan Thursdays.
>
> ### Book 5
> - The opening is about not wanting to get out of bed. Emperor, same problem. My notes: [[📖 Marcus Aurelius on the morning]].
>
> ### Books 6 to 8, gathered over the summer
> - What stands in the way becomes the way, said several times in several shapes. Collected in [[📖 Marcus Aurelius on what is in my control]], most of it while my finger was in tape.

```sylvics-view
EntityDashboardHero | {section: 2}
```
