---
tags:
  - figure
  - systems-thinking
  - environment
ContentType: Figure
Type: Scientist
Favorite: true
sylvics-up: "[[🏛️ 0. Figures Database]]"
sylvics-fullscreen: true
Dashboard_Prefix: FIGURE
Dashboard_Prefix_Color: "#f59e0b"
Header_Schema:
  - color: "#f59e0b"
    icon: 💼
    label: Profession
    key: occupation
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Field
    key: fields
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🌍
    label: Nationality
    key: nationality
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🌱
    label: Born
    key: birth
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🍂
    label: Died
    key: death
    type: date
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
    icon: 📜
    label: BIOGRAPHY
    fit: true
    key: fig_biography
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 💡
    label: CORE IDEAS
    fit: true
    key: fig_core_ideas
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🎯
    label: TAKEAWAYS
    key: fig_personal_takeaways
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🗓️
    label: Life
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🗒️
    label: TIMELINE
    key: fig_timeline
    type: observation_logs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    addLabel: + ADD EVENT
    addTitle: Add an event
    editTitle: Edit the event
    noTime: true
    dateFormat: D MMMM YYYY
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
    icon: 🧩
    label: KEY CONCEPTS
    key: fig_key_concepts
    hideEmpty: true
    type: link_list
    folder: 04 - Resources/4. 🧠 Micro-Knowledge/5. 🧩 Concepts
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#f59e0b"
    icon: 📖
    label: LITERATURE NOTES
    key: fig_literature_notes
    hideEmpty: true
    type: link_list
    folder: 05 - Literature
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#f59e0b"
    icon: 💎
    label: PERMANENT NOTES
    key: fig_pni
    hideEmpty: true
    type: link_list
    folder: 06 - Permanent
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#f59e0b"
    icon: 🏛️
    label: RELATED FIGURES
    key: fig_related_authors
    hideEmpty: true
    type: link_list
    folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/🏛️ Figures
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#f59e0b"
    icon: 🗂️
    label: RELATED NOTES
    key: fig_related
    hideEmpty: true
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 💬
    label: QUOTES AND FACTS
    hideEmpty: true
    key: ""
    type: custom_dataview
    folder: "00. 🧠 Micro-Knowledge Masterpage"
    options:
      - TABLE WITHOUT ID file.link AS "Note", regexreplace(regexreplace(file.folder, "^.*/", ""), "^[0-9]+[.] ", "") AS "Kind" FROM "04 - Resources/4. 🧠 Micro-Knowledge" WHERE contains(string(Author), replace(this.file.name, "🏛️ ", "")) OR contains(string(Source), replace(this.file.name, "🏛️ ", "")) OR contains(string(Fact_Details), replace(this.file.name, "🏛️ ", "")) OR contains(string(Thoughts), replace(this.file.name, "🏛️ ", "")) SORT file.folder ASC, file.name ASC LIMIT 30
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 📚
    label: WORKS
    hideEmpty: true
    key: ""
    type: custom_dataview
    folder: "00. 📚 Sources Masterpage"
    options:
      - TABLE WITHOUT ID file.link AS "Work", regexreplace(regexreplace(file.folder, "^.*/", ""), "^[0-9]+[.] ", "") AS "Kind" FROM "04 - Resources/5. 📚 Sources" WHERE contains(string(Author), replace(this.file.name, "🏛️ ", "")) OR contains(string(Authors), replace(this.file.name, "🏛️ ", "")) SORT file.name ASC LIMIT 30
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f59e0b"
    icon: 🔗
    label: MENTIONED IN
    hideEmpty: true
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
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
birth: 1941-03-13
death: 2001-02-20
nationality: American
occupation: Systems scientist, teacher and writer
fields: System dynamics, environmental science
fig_biography: |-
  Born in Elgin, Illinois, in 1941. She trained as a chemist, took a doctorate in biophysics at Harvard in 1968, and then joined the group at MIT that was building computer models of the world economy. She was lead author of *The Limits to Growth* (1972), the report of that work, which sold in the millions and was argued about for decades.

  She taught at Dartmouth College for most of her career, wrote a weekly newspaper column for some fifteen years, farmed, and in 1996 founded a small institute for sustainability in Vermont. She died in 2001 at fifty-nine, after a short illness. The manuscript she had been circulating since the early 1990s became [[📕 Thinking in Systems]], edited by Diana Wright: [[💡 Thinking in Systems was published seven years after Meadows died]].
fig_core_ideas: |-
  - **A stock changes only through its flows.** You cannot wish a level down; you can only change what goes in or what goes out. [[🧩 Stocks and flows]]
  - **Delays hide cause from effect**, so sensible people overreact. [[🧩 Delays in feedback]]
  - **Behaviour comes from structure.** Put different people in the same system and you tend to get the same results.
  - **Places to intervene are not equally strong.** Numbers and targets are the weakest; goals and the mindset behind them are the strongest. [[🧩 Leverage points]]
  - **You cannot control a system. You can listen to it and work with it.** That is the whole of [[📰 Dancing with Systems]].
fig_key_concepts:
  - "[[🧩 Stocks and flows]]"
  - "[[🧩 Feedback loops]]"
  - "[[🧩 Delays in feedback]]"
  - "[[🧩 Leverage points]]"
fig_timeline:
  - date: 1941-03-13
    text: Born in Elgin, Illinois
  - date: 1968-01-01
    precision: year
    text: Doctorate in biophysics from Harvard
  - date: 1972-01-01
    precision: year
    text: The Limits to Growth is published
  - date: 1996-01-01
    precision: year
    text: Founds the Sustainability Institute in Vermont
  - date: 1999-01-01
    precision: year
    text: The essay on leverage points appears in its final form
  - date: 2001-02-20
    text: Dies in New Hampshire
  - date: 2008-01-01
    precision: year
    text: Thinking in Systems is published
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 Meadows on stocks, flows and delays]]"
  - "[[📖 Meadows on why systems surprise us]]"
  - "[[📖 Meadows on leverage points]]"
  - "[[📖 Meadows on dancing with systems]]"
fig_pni:
  - "[[💎 A backlog is a stock and only the outflow shrinks it]]"
  - "[[💎 The structure of a system explains more than the people in it]]"
  - "[[💎 I can listen to a system but I cannot control it]]"
  - "[[💎 Delays make a sensible reaction look like the wrong one]]"
  - "[[💎 Changing a parameter is the weakest way to change a system]]"
fig_related_authors:
  - "[[🏛️ Herbert A. Simon]]"
  - "[[🏛️ W. Edwards Deming]]"
fig_personal_takeaways: |-
  She gave the year its vocabulary. I read the book in the first two weeks of January and by the 13th I had drawn the backlog as a bathtub, which is where [[💎 A backlog is a stock and only the outflow shrinks it]] comes from. Four literature notes and more permanent notes than any other author in the vault.

  **What I admire most is the register.** She writes about feedback loops the way a good neighbour explains a boiler: no jargon she has not earned, and a steady refusal to pretend she is in charge.

  *Slack in the System* is named in her spirit, if not with her permission.

  > [!note] One reservation
  > The models are persuasive partly because they are drawn so cleanly. A real team has loops nobody has drawn yet. She says this herself, in the dancing essay, which is why I trust the rest.

  **What I still want to read.**

  - *The Limits to Growth* itself. I know the arguments about it and have not read a page.
  - A selection of her newspaper columns.
  - Jay Forrester, who founded the method she worked in, beyond the one paper I read in October.
fig_related:
  - "[[🧭 Leverage points as a ladder]]"
  - "[[🔬 Industrial Dynamics - A Major Breakthrough for Decision Makers]]"
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Files: []
syl-icon: 🛁
created: 2025-01-12
updated: 2025-12-13
demo: true
---

```sylvics-view
EntityDashboardHero
```
