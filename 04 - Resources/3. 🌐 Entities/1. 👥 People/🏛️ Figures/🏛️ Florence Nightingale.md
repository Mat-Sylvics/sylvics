---
tags:
  - figure
  - statistics
  - nursing
ContentType: Figure
Type: Reformer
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
birth: 1820-05-12
death: 1910-08-13
nationality: English
occupation: Nurse, hospital reformer and statistician
fields: Nursing, public health, statistical graphics
fig_biography: |-
  Born in 1820 in Florence, the city she was named after, to a wealthy English family that did not want her to nurse. In 1854 she took a party of nurses to the British military hospital at Scutari during the Crimean War.

  The lamp is the part everyone knows. The part that matters to me came afterwards: back in England she spent years turning the army's mortality records into an argument, working with the statistician William Farr. In **1858** she became the first woman elected to the Statistical Society. *Notes on Nursing* followed in 1859 and the training school at St Thomas' Hospital in 1860. She worked from her rooms, often from bed, for another four decades and died in London at ninety.
fig_core_ideas: |-
  - **Most of the soldiers did not die of wounds.** They died of diseases that cleaner hospitals would have prevented, and she set the two causes side by side so nobody could miss it: [[💡 Florence Nightingale drew polar-area diagrams of army deaths]].
  - **A diagram is for the reader who will not read the table.** She designed for ministers, not for statisticians.
  - **A hospital's first duty is not to make things worse**: [[💬 It may seem a strange principle]].
  - **Count the same way everywhere**, or the hospitals cannot be compared at all. She pushed for uniform hospital statistics.
fig_key_concepts: []
fig_timeline:
  - date: 1820-05-12
    text: Born in Florence
  - date: 1854-11-01
    text: Arrives at the hospital at Scutari
  - date: 1858-01-01
    precision: year
    text: Publishes the polar-area diagrams; elected to the Statistical Society
  - date: 1859-01-01
    precision: year
    text: Notes on Nursing
  - date: 1860-01-01
    precision: year
    text: Training school for nurses opens at St Thomas' Hospital
  - date: 1910-08-13
    text: Dies in London
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 Spiegelhalter on asking a question of data]]"
fig_pni:
  - "[[💎 Evidence persuades when it compares]]"
  - "[[💎 A chart is an argument and can be cross-examined]]"
fig_related_authors:
  - "[[🏛️ John Snow]]"
  - "[[🏛️ Ronald Fisher]]"
fig_personal_takeaways: |-
  [[Adaeze Nwosu]] brought her up in the corridor after a Tuesday class. Adaeze manages a ward and is taking the course to argue with her hospital's dashboards, and she said, more or less, that Nightingale had already won that argument in the 1850s with coloured wedges.

  What I took: **the comparison is the message.** Deaths from disease next to deaths from wounds, month by month. A single total would have persuaded nobody. That, with [[🏛️ John Snow]] and his two water companies, is [[💎 Evidence persuades when it compares]].

  I think of her wedges whenever I am about to show a single league table of carriers. Two carriers side by side on the same lanes says more.
fig_related:
  - "[[Adaeze Nwosu]]"
  - "[[🧭 Five questions to ask a chart]]"
Related_Files: []
syl-icon: 📊
created: 2025-06-07
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero
```
