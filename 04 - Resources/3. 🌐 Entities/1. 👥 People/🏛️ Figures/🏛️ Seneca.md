---
tags:
  - figure
  - philosophy
  - stoicism
ContentType: Figure
Type: Philosopher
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
birth: 4 BC
death: 65 AD
nationality: Roman, born in Corduba in Hispania
occupation: Statesman, dramatist and Stoic philosopher
fields: Stoic ethics, tragedy, letters
fig_biography: |-
  Lucius Annaeus Seneca, born around 4 BC in Corduba and raised in Rome. Exiled to Corsica under Claudius in 41, recalled in 49 to tutor the young Nero, and for the first years of Nero's reign one of the two men who actually ran things. He withdrew from court in 62 and was ordered to take his own life in 65, after a conspiracy he may or may not have known about.

  He left tragedies, essays and the 124 letters to Lucilius.
fig_core_ideas: |-
  1. **Time is the one thing that is really ours**, and the one thing we hand out without counting. Letter 1, in [[📖 Seneca on time as the only possession]].
  2. **Life is long enough if it is not given away.** The argument of [[📰 On the Shortness of Life]]; my paraphrase is [[📖 Seneca on the shortness of life]].
  3. **Postponing is the expensive habit.** Tomorrow is not an account you can draw on.
  4. **Rehearse the loss in advance** so that it arrives as something already considered.
fig_key_concepts: []
fig_timeline:
  - date: c. 4 BC
    text: Born in Corduba
  - date: 0041-01-01
    precision: year
    text: Exiled to Corsica by Claudius
  - date: 0049-01-01
    precision: year
    text: Recalled to Rome as tutor to Nero
  - date: 0054-01-01
    precision: year
    text: Nero becomes emperor; Seneca is his adviser
  - date: 0062-01-01
    precision: year
    text: Withdraws from public life and writes the letters
  - date: 0065-01-01
    precision: year
    text: Ordered to die after the Pisonian conspiracy
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 Seneca on time as the only possession]]"
  - "[[📖 Seneca on the shortness of life]]"
fig_pni:
  - "[[💎 Time is the only thing I own that cannot be earned back]]"
fig_related_authors:
  - "[[🏛️ Arnold Bennett]]"
  - "[[🏛️ Marcus Aurelius]]"
fig_personal_takeaways: |-
  > [!note] The contradictions, stated plainly
  > He praised simplicity and was **one of the richest men in Rome**. He wrote about virtue and served Nero. I do not think this cancels the letters. It does mean I read them as advice from someone who found it hard, which is the only kind I believe anyway.

  One letter on Sunday mornings, in Gummere's translation, before the call with Ines. He is better company than Marcus and less trustworthy, and I have stopped minding. The Stoicism episodes of [[🎙️ In Our Time]] gave me the court politics I was missing; they made the letters sadder and more useful.

  What I took into the year: **count the hours I give away as carefully as the euros.** The sabbatical fund is that sentence with a bank account.
fig_related:
  - "[[🎙️ In Our Time]]"
  - "[[⚓ Time is the only thing I own]]"
  - "[[🪷 Evening review in the Stoic manner]]"
  - "[[🔭 Stoic exercises that survive contact with a week]]"
Related_Files: []
syl-icon: ⏳
created: 2025-01-26
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero
```
