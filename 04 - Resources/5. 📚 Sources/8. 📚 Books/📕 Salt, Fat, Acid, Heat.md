---
ContentType: Media
Type: Book
Author: Samin Nosrat
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Salt, Fat, Acid, Heat Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: true
Date_started: 2025-07-26
Date_finished: 2025-08-15
Genre:
  - Non-Fiction
  - Cooking
Book_Status: 🗂️ Library
Web_Links:
  - title: Book site
    url: https://www.saltfatacidheat.com/
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟢 Applied
Linked_Skill: ""
Tags:
  - cooking
Quick_Jots: |-
  - A birthday present from [[Emil Reuter]] in March, handed over the counter with the words *read the first half, cook the second*. It sat on the shelf for four months looking at me.
  - Started on Saturday 26 July, the day of the binoculars, when things had begun to lift. Finished on Friday 15 August.
  - Half the book is four long lessons and half is recipes. I read the lessons straight through like a textbook, which nobody warned me a cookbook could be, and Wendy MacNaughton's drawings make the charts a pleasure.
  - **It changed how I salt.** Earlier, more, and from higher up. [[Jonas Reuter|Jonas]] noticed in a week and Emil pretended not to.
  - Book eleven for [[🎯 Finish 16 books and keep notes on the ones that matter]], and the only one this year with olive oil on page 57.
  - Inscribed, in Emil's capitals: *salt first*.
  - Yes, the quote filed with a cookbook is [[🏛️ Francis Bacon]]'s [[💬 Some books are to be tasted]]. This one was tasted, then chewed and digested, more or less in his order.
  - Taste, adjust, taste again is a [[🧩 Feedback loops|feedback loop]] with a spoon in it. I did not expect the systems vocabulary to follow me to the stove.
Core_Thesis: "Four things decide whether food tastes good: **salt** brings out flavour, **fat** carries it and makes texture, **acid** balances, and **heat** decides what the food becomes. Learn what each one does and how to adjust it by tasting, and a recipe turns from a set of orders into a suggestion."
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
Pages_Read: 480
Total_Pages: 480
Quotes_list:
  - "[[💬 Some books are to be tasted]]"
Concepts_list:
  - "[[🧩 Feedback loops]]"
Lit_Notes_list:
  - "[[📖 Nosrat on the four elements]]"
Perm_Notes_list:
  - "[[💎 Standardising the boring part is what frees the interesting part]]"
Related_Figures_list:
  - "[[🏛️ Francis Bacon]]"
syl-icon: 🧂
Dashboard_Prefix: BOOK
created: 2025-07-26
updated: 2025-09-28
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Salt meat the day before, not at the stove. The proof is [[🥘 Roast chicken, salted the day before]], now the standing order for any Sunday when Jonas does not cook.
> - Taste, adjust, taste. When a dish is flat, the missing thing is usually acid and not more salt. A squeeze of lemon rescued the lentil dal three times in August.
> - Salt the pasta water until it tastes of the sea, and the beans from the start.
> - Choose the fat for the cuisine before choosing anything else.
> - The current focus in [[🪁 Cooking]] is still the first lesson: salting earlier.
> - It is also why [[🔹 Cook dinner at home]] stopped feeling like a chore in August.
>
> **Who I would give it to**
>
> [[Ines Castellan|Ines]], who cooks like a nurse on nights: fast, competent and unseasoned. A wedding-list candidate.
>
> [[Caleb Ostrow|Caleb]], who would enjoy the chemistry and then explain it to me.
>
> Not Jonas. He cooks by eye on Sundays and gets there anyway, and being told why would only slow him down.
>
> I told Emil it was the best present of the year. He said it is the book he gives to people he would like to keep feeding.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### Salt
> - Salt needs time to travel. Added early it seasons from within; added at the end it sits on top. Different salts measure differently by volume, which explained a decade of my inconsistent soup.
>
> ### Fat
> - Fat as a cooking medium, a main ingredient and a seasoning, and how it produces crisp, creamy, flaky, tender or light. The map of which fats belong to which kitchens is the page I photographed.
>
> ### Acid
> - The balancing element, and the one home cooks forget. Acid in the cooking and acid at the table do different jobs.
>
> ### Heat
> - Gentle or intense, and what each does to proteins, starch and sugar. The idea that an oven is not an even box of temperature but a place with weather in it.
>
> ### The recipes
> - Built as patterns with variations. I have cooked five. The chicken is the one that stayed.
>
> What I took from it as an idea, apart from dinner, is in [[📖 Nosrat on the four elements]]: a framework small enough to hold in the head is what makes improvising safe. It sits beside a book about shipping containers in my notes, to my own surprise, under [[💎 Standardising the boring part is what frees the interesting part]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
