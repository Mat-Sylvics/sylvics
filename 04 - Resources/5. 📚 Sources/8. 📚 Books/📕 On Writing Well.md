---
ContentType: Media
Type: Book
Author: William Zinsser
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/On Writing Well Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: false
Date_started: 2025-10-27
Date_finished: 2025-11-08
Genre:
  - Non-Fiction
  - Classic
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/On_Writing_Well
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: "[[♦️ Writing clearly]]"
Tags:
  - writing
Quick_Jots: |-
  - Bought at [[🛒 Folio Books]] on Monday 27 October, on the way back from the post office, the same day [[Leona Abara|Leona]] asked for a second workshop. The thirtieth-anniversary paperback, 321 pages.
  - Finished on Saturday 8 November, before the cello suites at Depot 9.
  - First published in 1976 and revised by him for decades. Some of the examples are of their time. The first seven chapters are not.
  - He is warm and he is merciless, and he shows his own crossed-out manuscript pages to prove he means it.
  - It changed how I edit *Slack in the System*: I now cut before I polish. Book fifteen for [[🎯 Finish 16 books and keep notes on the ones that matter]].
  - Kept beside it: [[🏛️ Francis Bacon]]'s [[💬 Reading maketh a full man]], for its last clause, the one about writing.
  - Clutter is a tax on the reader's [[🧩 Working memory limits|working memory]]: every spare word is one more thing to hold while waiting for the verb.
Core_Thesis: Good non-fiction is the result of **taking things out**. Every word that does no work, every long word that could be short, every qualifier that protects the writer and tells the reader nothing, weakens the sentence it sits in. Clear writing comes from clear thinking, so when a sentence will not come right the fault is usually upstream of the sentence.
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
Pages_Read: 321
Total_Pages: 321
Quotes_list:
  - "[[💬 Reading maketh a full man]]"
Concepts_list:
  - "[[🧩 Working memory limits]]"
Lit_Notes_list:
  - "[[📖 Zinsser on clutter]]"
Perm_Notes_list:
  - "[[💎 Clutter is a failure of thinking before it is a failure of style]]"
  - "[[💎 Writing is how I find out whether I understand]]"
Related_Figures_list:
  - "[[🏛️ Francis Bacon]]"
syl-icon: ✂️
Dashboard_Prefix: BOOK
created: 2025-10-27
updated: 2025-11-20
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Bracket first, delete second. Put brackets round everything that could go, read the sentence without them, and only then cut. It is less frightening than deleting and ends in the same place.
> - Cut the first paragraph. It is nearly always me clearing my throat. This became [[📝 Issue 51 - Cut the first paragraph]].
> - One reader, one point, one tense. Decide all three before the first sentence.
> - Write for myself and trust that the reader is as intelligent as I am and merely busy.
> - Practice log for [[♦️ Writing clearly]]: every issue of [[📂 Slack in the System - 2025 issues]] from 51 onwards gets the pencil pass.
>
> **What it changed, by date**
>
> - *2025-11-08*: Finished. Wrote the literature note the same afternoon, for once inside my own one-week rule.
> - *2025-11-09*: Went through the draft of issue 51 with a pencil and bracketed every word that was doing no work. Ninety-one brackets in nine hundred words.
> - *2025-11-16*: Re-read Orwell's essay on the back of this and wrote the note. Same argument, angrier.
> - *2025-11-20*: Issue 51 sent. The first paragraph of the draft is gone and nobody will ever miss it. The issue is about exactly that.
>
> **Who I would give it to**
>
> [[Sam Okoye|Sam]], who writes specs like novels. I have ordered him a copy for January and will say it is from the team.
>
> **Yuki Tanaka**, who does not need it, and would enjoy being agreed with.
>
> Not [[Noor Haddad|Noor]]. She is an editor, she read it at twenty-two, and her three comments have been teaching me the same thing one cut at a time since 2023. See [[🧭 Noor's three comments]].

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Simplicity
> - The reader is someone with a short attention span and many other claims on it. If they are lost, the writer has not been careful enough. He reproduces two of his own typescript pages with the cuts marked, and I looked at those pages for longer than I read some chapters.
>
> ### Clutter
> - A catalogue of the habits that swell a sentence: the pompous phrase for the plain word, the adverb that repeats its verb, the little qualifiers. Notes: [[📖 Zinsser on clutter]].
>
> ### Style and the audience
> - Strip down first, then build back only what is yours. And the audience is yourself, which sounds arrogant and is in practice a discipline.
>
> ### Unity
> - Choose the pronoun, the tense and the mood, and hold them. Decide how much ground to cover and cover less.
>
> ### The lead and the ending
> - The first sentence must pull the reader to the second. And stop when you are done: an ending that summarises is an insult to someone who has just read the piece.
>
> ### The forms
> - Interviews, travel, memoir, science, business. I read business and science properly and skimmed sport. The business chapter says institutions do not write, people do, which I have now said twice in spec reviews.
>
> ### Attitudes
> - The late chapters on confidence, on enjoying it, on the decisions a writer makes one at a time. Gentler, and where the book earns its reputation as company and not only instruction.

```sylvics-view
EntityDashboardHero | {section: 2}
```
