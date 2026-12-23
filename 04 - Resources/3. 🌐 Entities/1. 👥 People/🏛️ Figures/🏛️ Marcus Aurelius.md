---
tags:
  - figure
  - philosophy
  - stoicism
ContentType: Figure
Type: Philosopher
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
birth: 0121-04-26
death: 0180-03-17
nationality: Roman
occupation: Emperor and Stoic philosopher
fields: Stoic ethics, statecraft
fig_biography: |-
  Born in Rome in 121, adopted by Antoninus Pius in 138 and emperor from 161 until his death on campaign in 180. For the first eight years he shared the office with Lucius Verus. Most of his reign went on things he did not choose: war on the Danube frontier and a long epidemic.

  The book we call [[📕 Meditations]] is a set of notes in Greek, written to himself over roughly his last decade. It had no title and no reader in mind.
fig_core_ideas: |-
  - **Sort what is yours from what is not.** Judgement and effort are mine; outcomes, other people and the weather are not. My collected passages are in [[📖 Marcus Aurelius on what is in my control]].
  - **Get up and do the work of a human being.** Book 5 opens with a man arguing with his own blanket, see [[📖 Marcus Aurelius on the morning]].
  - **The thing in the way is material.** I keep this as an axiom: [[⚓ The obstacle is part of the work]].
  - **Do not become like the person who wronged you.** Short, and harder than the other three.
fig_key_concepts: []
fig_timeline:
  - date: 0121-04-26
    text: Born in Rome
  - date: 0138-01-01
    precision: year
    text: Adopted by Antoninus Pius and marked out as a successor
  - date: 0161-01-01
    precision: year
    text: Becomes emperor, at first jointly with Lucius Verus
  - date: 0169-01-01
    precision: year
    text: Sole emperor after the death of Verus
  - date: 0180-03-17
    text: Dies on campaign; his son Commodus succeeds him
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 Marcus Aurelius on the morning]]"
  - "[[📖 Marcus Aurelius on what is in my control]]"
fig_pni:
  - "[[💎 The first hour of the day decides who owns the rest]]"
  - "[[💎 The obstacle in front of the work is part of the work]]"
  - "[[💎 I can listen to a system but I cannot control it]]"
fig_related_authors:
  - "[[🏛️ Seneca]]"
fig_personal_takeaways: |-
  No title and no reader in mind: **that is the whole reason I trust it.**

  He wrote to himself, not to be read. Nobody was going to mark it, share it or subscribe to it, and it is still the most useful notebook I know. Every time I am tempted to tidy this vault for an imaginary visitor I think of a tired man in a tent repeating the same four reminders for ten years.

  > [!note] How I read him
  > A few paragraphs most mornings in George Long's translation, never in order. It is not a book to finish. In July the line I needed was [[💬 The best way of avenging thyself]], and I will leave it at that.

  **What I still want to read.**

  - A modern translation beside Long, to see how much of the *thee* and *thou* is him and how much is 1862.
  - Epictetus, since Marcus keeps thanking him.
  - A plain history of the reign. I know the notebook and almost nothing about the job.
fig_related:
  - "[[⚓ The obstacle is part of the work]]"
  - "[[🪷 The view from above]]"
  - "[[🎙️ In Our Time]]"
Related_Files: []
syl-icon: 🌅
created: 2025-01-06
updated: 2025-12-27
demo: true
---

```sylvics-view
EntityDashboardHero
```
