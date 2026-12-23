---
tags:
  - figure
  - computing
  - programming
ContentType: Figure
Type: Computer scientist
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
birth: 1906-12-09
death: 1992-01-01
nationality: American
occupation: Computer scientist and naval officer
fields: Programming languages, compilers
fig_biography: |-
  Born in New York City in 1906. She took a doctorate in mathematics at Yale in 1934 and taught at Vassar until the war, then joined the United States Naval Reserve and was sent to Harvard to program the Mark I, one of the first large calculating machines.

  In the early 1950s her team built a program that assembled other programs out of stored routines, see [[💡 Grace Hopper's team completed an early compiler in 1952]]. She then argued, against most of her colleagues, that people should be able to write programs in something close to English. That work fed directly into COBOL at the end of the decade. She retired from the navy in 1986 as a rear admiral, at seventy-nine.
fig_core_ideas: |-
  - **Let the machine do the translating.** A person should state the problem in words a business can read; the computer can turn it into its own code.
  - **Make the abstract thing something you can hold.** She handed out lengths of wire about thirty centimetres long: the distance electricity travels in a billionth of a second.
  - **Objections of the form *we have always done it this way* are not arguments.**
fig_key_concepts: []
fig_timeline:
  - date: 1906-12-09
    text: Born in New York City
  - date: 1934-01-01
    precision: year
    text: Doctorate in mathematics from Yale
  - date: 1943-12-01
    text: Joins the Naval Reserve
  - date: 1944-01-01
    precision: year
    text: Begins programming the Harvard Mark I
  - date: 1952-01-01
    precision: year
    text: The A-0 system
  - date: 1959-01-01
    precision: year
    text: Takes part in the meetings that define COBOL
  - date: 1986-01-01
    precision: year
    text: Retires from the navy as a rear admiral
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes: []
fig_pni: []
fig_related_authors:
  - "[[🏛️ Ada Lovelace]]"
fig_personal_takeaways: |-
  The piece of wire is the thing. A nanosecond means nothing to a room of admirals until it is thirty centimetres long and in their hands. That is [[🎭 The Clear Explainer]] done properly: **plain without being false.**

  It is the standard I hold an issue of the newsletter to, and mostly miss: one object the reader can pick up, in place of three paragraphs explaining why they should care.
fig_related:
  - "[[🎭 The Clear Explainer]]"
  - "[[📂 Slack in the System - 2025 issues]]"
Related_Files: []
syl-icon: 🚢
created: 2025-10-12
updated: 2025-10-20
demo: true
---

```sylvics-view
EntityDashboardHero
```
