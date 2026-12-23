---
ContentType: Media
Type: Book
Author: Oliver Burkeman
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/8. 📚 Books/Four Thousand Weeks Cover.jpg]]"
Rating: ⭐⭐⭐⭐
Favorite: true
Date_started: 2025-07-09
Date_finished: 2025-07-19
Genre:
  - Non-Fiction
  - Philosophy
  - Self-Help
Book_Status: 🗂️ Library
Web_Links:
  - title: Wikipedia entry
    url: https://en.wikipedia.org/wiki/Four_Thousand_Weeks:_Time_Management_for_Mortals
  - title: Author page
    url: https://www.oliverburkeman.com/books
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Implementation_Status: 🟡 Ongoing
Linked_Skill: ""
Tags:
  - productivity
  - philosophy
Quick_Jots: |-
  - Started on Wednesday 9 July, the second day of the heat. Finished on Saturday the 19th in one long sitting with the shutters closed and the fan on.
  - A book about time management whose first move is to say that time cannot be managed. I was in the right state to hear it: see [[🕯️ The flat weeks]].
  - The title is the arithmetic. Eighty years is about four thousand weeks. I am on roughly week 1,790 and did the sum on the tram, which was a mistake before a planning meeting.
  - He is funny, and he has plainly tried every system himself. That counts for more with me than it should.
  - It did not fix July. It changed what I thought July was evidence of.
  - Book ten for [[🎯 Finish 16 books and keep notes on the ones that matter]], and the only one this year I would call well timed.
  - No lines copied from it. What I read beside it were the old versions of the same thought: [[🏛️ Seneca]]'s [[💬 While we are postponing, life speeds]] and Marcus telling himself [[💬 Since it is possible that thou]]. Two thousand years apart and the same arithmetic.
  - The decision it touched directly was [[📜 Skip the 17 July issue]].
Core_Thesis: The trouble is not that we manage time badly. It is that a life is **finite** and the list of worthwhile things is not, so no method will ever get you to the bottom of it. Getting faster only raises the flow in. The honest alternative is to choose a few things, do them, and accept on purpose that the rest will be neglected.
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
Pages_Read: 288
Total_Pages: 288
Quotes_list:
  - "[[💬 While we are postponing, life speeds]]"
  - "[[💬 Since it is possible that thou]]"
Concepts_list:
  - "[[🧩 Stocks and flows]]"
Lit_Notes_list:
  - "[[📖 Burkeman on finitude]]"
Perm_Notes_list:
  - "[[💎 There will always be more to do than a life can hold]]"
  - "[[💎 Rest is part of the programme and not a reward for it]]"
Related_Figures_list:
  - "[[🏛️ Seneca]]"
syl-icon: ⏳
Dashboard_Prefix: BOOK
created: 2025-07-09
updated: 2025-08-03
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Decide what to be bad at this quarter, out loud, before the quarter decides for me. In July that was the 17 July issue.
> - Keep the list of things in progress short enough to count on one hand. Everything else waits in a queue I am allowed to look at and not touch.
> - Stop treating rest as the prize for a cleared deck. The deck does not clear. This is now [[💎 Rest is part of the programme and not a reward for it]], and [[Bram Keller|Bram]] had been saying it about deload weeks since January.
> - Do the important thing for the first hour and let the small things pile up, because they will pile up anyway.
> - The claim I carried out of it: [[💎 There will always be more to do than a life can hold]].
>
> **Who I would give it to**
>
> [[Sam Okoye|Sam]], eventually, though not in the month of his promotion. He still believes the inbox has a floor.
>
> [[Jonas Reuter|Jonas]], who would agree with every page and then go back to the studio until ten.
>
> Not anyone who is properly low. It is a book for the tired and the over-organised, and I happened to be both. I lent my copy to [[Noor Haddad|Noor]] in August and she returned it with one corner turned down, at the chapter on patience.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> ### The limit-embracing life
> - Before clocks, nobody *had* time to use well or badly. Once time became a resource, it became something you could fail at.
>
> ### The efficiency trap
> - Answer e-mail faster and you get more e-mail. Clear the backlog and people learn that you clear backlogs. I have written three newsletter issues about this exact loop at work and had never once turned it on my own week.
> - In my vocabulary: speed raises the inflow. Only choosing changes the level of the stock. See [[💎 A backlog is a stock and only the outflow shrinks it]].
>
> ### Facing finitude
> - The philosophical middle. Heavier going, and the part I would have skipped in a better month. The point that landed: choosing one thing means losing the others, and the loss is the proof that the choice was real.
>
> ### Becoming a better procrastinator
> - Everyone neglects almost everything. The only question is whether you pick what gets neglected. Three rules I kept: pay yourself first with time, limit work in progress, and resist the middling priorities, which are more dangerous than the bad ones.
>
> ### We never really have time
> - Plans are statements of intent, not claims on the future. He is gentle about this and I, a person with a launch date burned into her February, was not.
>
> ### Staying on the bus
> - Patience as a skill: stay with a problem past the point where it becomes uncomfortable, because the original work is further down the same road.
>
> ### The appendix
> - Ten practical tools at the back. I use two: a fixed short list of what is open, and deciding in advance what to fail at.
>
> My notes on all of it: [[📖 Burkeman on finitude]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
