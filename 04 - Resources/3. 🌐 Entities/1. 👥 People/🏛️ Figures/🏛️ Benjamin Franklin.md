---
tags:
  - figure
  - science
  - writing
ContentType: Figure
Type: Polymath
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
birth: 1706-01-17
death: 1790-04-17
nationality: American
occupation: Printer, scientist, writer and statesman
fields: Printing, electricity, civic life, diplomacy
fig_biography: |-
  Born in Boston in 1706, the fifteenth child of a candle maker, and apprenticed to his brother's printing shop at twelve. He ran away to Philadelphia at seventeen and built a printing business there, along with a lending library, a fire company and a discussion club.

  He retired from the shop in his forties to work on electricity, and spent the second half of his life in politics and diplomacy: he signed both the Declaration of Independence and the Constitution, and represented the new country in France.

  He began the memoir in 1771 and never finished it.
fig_core_ideas: |-
  - **Thirteen virtues, one per week**, in a rotation that covers the list four times a year.
  - **A little book of marks.** One page per week, a column per day, a row per virtue, a dot for every lapse. The aim was a clean page.
  - **He admits he never got there**, and says he was better and happier for the attempt than he would have been without it.
  - **Order defeated him.** The virtue about everything having its place was the one he gave up on, and he tells a story against himself about a man who decides he likes his axe speckled.
fig_key_concepts: []
fig_timeline:
  - date: 1706-01-17
    text: Born in Boston
  - date: 1723-01-01
    precision: year
    text: Arrives in Philadelphia aged seventeen
  - date: 1732-01-01
    precision: year
    text: First edition of Poor Richard's Almanack goes to press
  - date: 1752-01-01
    precision: year
    text: The kite experiment on lightning and electricity
  - date: 1771-01-01
    precision: year
    text: Begins the memoir
  - date: 1776-01-01
    precision: year
    text: Signs the Declaration of Independence
  - date: 1790-04-17
    text: Dies in Philadelphia
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 Franklin on the thirteen virtues]]"
fig_pni:
  - "[[💎 A scorecard helps until it becomes the goal]]"
fig_related_authors:
  - "[[🏛️ Ralph Waldo Emerson]]"
  - "[[🏛️ Francis Bacon]]"
fig_personal_takeaways: |-
  I never finished it either. [[📕 The Autobiography of Benjamin Franklin]] is filed as **abandoned**, halfway, in June.

  I kept twenty pages of a two-hundred-page book and they were worth the other hundred and eighty. The little book of marks is a habit tracker from the 1720s, and his honesty about it is the useful part: the chart helped him, and chasing a clean chart did not.

  That is [[💎 A scorecard helps until it becomes the goal]], which I now apply to my own habit grid and, less comfortably, to the carrier scores at work.

  *Filing note:* [[💬 Well done is better than well said]] is from the almanack, not the memoir. I had it wrong for years.
fig_related:
  - "[[🧪 Franklin's chart for one value a week]]"
  - "[[💬 Some books are to be tasted]]"
Related_Files: []
syl-icon: 🪁
created: 2025-06-08
updated: 2025-06-22
demo: true
---

```sylvics-view
EntityDashboardHero
```
