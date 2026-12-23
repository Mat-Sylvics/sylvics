---
ContentType: Media
Type: Book
Author: Marc Levinson
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/The Box Cover.jpg]]"
Rating: ⭐⭐⭐⭐⭐
Favorite: true
Date_started: 2025-05-12
Date_finished: 2025-05-24
Genre:
  - Non-Fiction
  - History
  - Business
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/The_Box_(Levinson_book)
  - title: Publisher page
    url: https://press.princeton.edu/books/paperback/9780691170817/the-box
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: "[[♦️ Systems thinking]]"
Tags:
  - operations
  - history
  - logistics
Quick_Jots: |-
  - Bought as holiday reading, started on 12 May, the first day of the new structure at work, and carried to Lisbon in hand luggage. See [[✈️ Lisbon and Sintra in May]].
  - On Monday 19 May I read the chapter on the first voyage on a bench in Cacilhas, **facing an actual container terminal across the water**. [[Jonas Reuter|Jonas]] photographed me doing it and said nothing, loudly. That day is [[2025-05-19-Monday]].
  - Finished in the air on the 24th, somewhere over the Bay of Biscay.
  - It turned out to be about my job. [[🏢 Halden Freight Systems]] exists because a steel box made freight cheap enough for the paperwork to become the expensive part.
  - A favourite. The best book about a boring object I have read, and I say that as someone who named her cat Pallet.
  - The just-in-time chapter is where [[🧩 Pull systems]] meets the sea, and it sent me to [[🏛️ Taiichi Ohno]] in October. No lines copied from a book in copyright; the one I keep beside it is Marcus on change, [[💬 The universe is transformation life is]], which is a fair summary of what happened to every old port in the story.
  - What the box could not absorb is what my product lives on, and how much of that one person can handle in a shift is [[🧩 Exception budget]].
Core_Thesis: "The container did not change the world by being a clever box. It changed the world when **everything around the box was made to fit it**: ships, cranes, lorries, rail wagons, port layouts, labour agreements, and after a long fight the dimensions and corner fittings themselves. Once the whole chain was standard, the cost of moving goods fell so far that distance stopped being a reason to make things nearby. The winners and the losers were mostly decided by who rebuilt around the box first."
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
Pages_Read: 376
Total_Pages: 376
Quotes_list:
  - "[[💬 The universe is transformation life is]]"
Concepts_list:
  - "[[🧩 Pull systems]]"
  - "[[🧩 Exception budget]]"
Lit_Notes_list:
  - "[[📖 Levinson on the container]]"
Perm_Notes_list:
  - "[[💎 Standardising the boring part is what frees the interesting part]]"
  - "[[💎 An exception is information about the process and not a nuisance in it]]"
Related_Figures_list:
  - "[[🏛️ Taiichi Ohno]]"
syl-icon: 🚢
Dashboard_Prefix: BOOK
created: 2025-05-12
updated: 2025-06-01
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - When something will not scale, look at what surrounds it before redesigning the thing itself. The box was decades old before anyone rebuilt the dock around it.
> - A standard is a negotiated loss. Every party gives up a size that suited them. Remember this the next time three customers each want their own exception codes.
> - What cannot be standardised is where the product is. In my world that is the exception: the late vessel, the damaged seal, the missing document. See [[💎 An exception is information about the process and not a nuisance in it]].
> - Book eight for [[🎯 Finish 16 books and keep notes on the ones that matter]].
> - Where it went: [[📝 Issue 40 - A box that changed the map]], and the same story for the ears in [[🎙️ Containers]].
>
> **Who I would give it to**
>
> **Dad** would have had it finished in a weekend and corrected the crane chapter in pencil. I thought that on the ferry and it was fine.
>
> [[Priya Raman|Priya]], in return for [[📕 The Goal]]. I sent her the title from the airport.
>
> [[Edith Brouwer|Edith]], who corrects the captions at the [[🏛️ Vellan Maritime Museum]] and would enjoy finding out which ones the book supports. I went back there afterwards with the book in my bag and looked at the model quay differently: every hook and sling in that case is a cost the box removed.
>
> Anyone new at Halden who wonders why a transport platform has a product area called exceptions.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The world the box made
> - Before containers, cargo was handled piece by piece, and the port could cost more than the ocean. Docks were crowded, slow and leaky, and whole neighbourhoods lived off that slowness.
>
> ### The trucker
> - Malcom McLean was a road haulier, not a shipping man, which is why he saw a ship as a way of moving lorry trailers. In April 1956 a converted tanker, the *Ideal-X*, sailed from Newark to Houston with fifty-eight boxes on deck. I keep the date as [[💡 The first container voyage left Newark in April 1956]].
> - Read on the bench in Cacilhas. The cranes opposite were doing in ninety seconds what the chapter says once took a gang of men most of a morning.
>
> ### The fight on the docks
> - Two coasts, two unions, two bargains. The men whose work was disappearing negotiated what the disappearance would cost. Levinson is fair to them, and it is the most human part of the book.
>
> ### Setting the standard
> - Years of committees over lengths, strengths and the casting on each corner. Dull to live through, and the hinge of the whole story. This is where [[💎 Standardising the boring part is what frees the interesting part]] comes from.
>
> ### War, then ports
> - Military supply to Vietnam proved the system at scale. After that, old ports that could not find the land for it declined, and new ones with nothing but space and a motorway grew.
>
> ### Just in time
> - Cheap, reliable freight made long supply chains possible, and long supply chains made my industry. The last chapters are a little breathless. The earlier ones earn them.
>
> Notes: [[📖 Levinson on the container]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
