---
tags:
  - figure
  - operations
  - lean
ContentType: Figure
Type: Engineer
Favorite: false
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
birth: 1912-02-29
death: 1990-05-28
nationality: Japanese
occupation: Industrial engineer and executive
fields: Manufacturing, operations
fig_biography: |-
  Born in 1912 in Dalian, China, to Japanese parents. He joined the Toyoda textile business in 1932 and moved to the car company in 1943, where he ran machine shops and then whole plants.

  Over about three decades on the shop floor he and his colleagues worked out the methods now known as the Toyota Production System: build only what the next step has asked for, stop the line when something is wrong, and treat every stockpile as a hidden problem. His short book on it appeared in Japanese in 1978 and in English ten years later as [[📕 Toyota Production System]].
fig_core_ideas: |-
  - **Overproduction is the worst waste**, because it hides all the others under a pile of finished parts.
  - **Pull, not push.** The later step takes what it needs and the earlier step makes only that: [[🧩 Pull systems]]. The idea came from a shop, see [[💡 Ohno took the idea of pull from American supermarkets]].
  - **Ask why five times** before fixing anything.
  - **Go and stand where the work is.** He distrusted reports, including his own.
fig_key_concepts:
  - "[[🧩 Pull systems]]"
fig_timeline:
  - date: 1912-02-29
    text: Born in Dalian, China, to Japanese parents
  - date: 1932-01-01
    precision: year
    text: Joins the Toyoda spinning and weaving business
  - date: 1943-01-01
    precision: year
    text: Moves to the Toyota Motor Company
  - date: 1975-01-01
    precision: year
    text: Becomes executive vice president of Toyota
  - date: 1978-01-01
    precision: year
    text: Retires from Toyota; his book on the system appears in Japanese
  - date: 1988-01-01
    precision: year
    text: English edition, Toyota Production System
  - date: 1990-05-28
    text: Dies in Toyota City
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 Ohno on waste and pull]]"
fig_pni:
  - "[[💎 Pull beats push when the downstream step knows more]]"
  - "[[💎 Local efficiency can lower the output of the whole]]"
  - "[[💎 An exception is information about the process and not a nuisance in it]]"
fig_related_authors:
  - "[[🏛️ W. Edwards Deming]]"
fig_personal_takeaways: |-
  Read in bed during the October cold, when I was producing nothing at all, which felt like the right conditions. He is **short, stubborn and repeats himself**, like someone who has explained this to managers for thirty years.

  The Exceptions Inbox was a push system until January: we sent dispatchers everything we could detect. Rafael's complaint that the list was too long is Ohno's point in one sentence. Hence [[💎 Pull beats push when the downstream step knows more]].

  > [!note] Caution
  > A car plant is not a product team. I take the questions and leave the stopwatch.
fig_related:
  - "[[🔤 Kanban]]"
  - "[[📂 Exceptions Inbox general availability]]"
Related_Files: []
syl-icon: 🏭
created: 2025-10-14
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
