---
tags:
  - figure
  - psychology
  - philosophy
ContentType: Figure
Type: Psychologist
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
birth: 1842-01-11
death: 1910-08-26
nationality: American
occupation: Psychologist and philosopher
fields: Psychology, pragmatism
fig_biography: |-
  Born in New York City in 1842, the elder brother of the novelist Henry James. He trained as a physician, took his medical degree at Harvard in 1869, never practised, and spent his working life teaching there: physiology first, then psychology, then philosophy.

  *The Principles of Psychology* took him twelve years and appeared in two volumes in 1890. He later wrote *The Varieties of Religious Experience* (1902) and *Pragmatism* (1907).
fig_core_ideas: |-
  - **Habit is what keeps the whole machine turning.** Society's and mine. His image is in [[💬 Habit is thus the enormous fly-wheel]].
  - **Hand the routine to the nervous system** so that attention is free for the things that deserve it: [[💬 The great thing, then, in all]].
  - **Start a new habit with as much force as possible** and never let an exception in until it has taken root.
  - **Act on a resolution at the first chance.** A feeling that is not turned into an act is spent.

  I disagree with the third one, at length, in [[📖 James on habit]]. One missed day did not undo my walks.
fig_key_concepts: []
fig_timeline:
  - date: 1842-01-11
    text: Born in New York City
  - date: 1869-01-01
    precision: year
    text: Medical degree from Harvard; he never practises
  - date: 1873-01-01
    precision: year
    text: Begins teaching at Harvard, physiology first
  - date: 1878-01-01
    precision: year
    text: Signs the contract for a textbook of psychology, expected in two years
  - date: 1890-01-01
    precision: year
    text: The Principles of Psychology, two volumes, twelve years after the contract
  - date: 1902-01-01
    precision: year
    text: The Varieties of Religious Experience
  - date: 1907-01-01
    precision: year
    text: Pragmatism
  - date: 1910-08-26
    text: Dies at Chocorua, New Hampshire
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 James on habit]]"
fig_pni:
  - "[[💎 A habit needs a fixed cue more than it needs motivation]]"
  - "[[💎 One missed day does not break a habit]]"
fig_related_authors:
  - "[[🏛️ Ralph Waldo Emerson]]"
  - "[[🏛️ Hermann Ebbinghaus]]"
fig_personal_takeaways: |-
  I have read exactly one chapter of *The Principles*, [[📕 The Principles of Psychology, chapter IV - Habit]], twice, in the week after the launch slipped. *Varieties* and *Pragmatism* I have not opened.

  My way into habit as a subject, 135 years late. What surprised me was the tone: he is not selling anything. He describes a nervous system that will form grooves whether I choose them or not, so I might as well choose.

  The practical residue is [[💎 A habit needs a fixed cue more than it needs motivation]]. Every habit that survived this year is bolted to something that already happens: the kettle, the tram, the laptop lid closing.
fig_related:
  - "[[🔬 How are habits formed - Modelling habit formation in the real world]]"
  - "[[💡 The median time to form a habit in one study was 66 days]]"
  - "[[🔹 Walk before screens]]"
Related_Files: []
syl-icon: 🧠
created: 2025-02-22
updated: 2025-03-02
demo: true
---

```sylvics-view
EntityDashboardHero
```
