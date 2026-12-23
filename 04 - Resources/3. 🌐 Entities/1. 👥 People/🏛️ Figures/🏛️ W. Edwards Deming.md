---
tags:
  - figure
  - statistics
  - quality
ContentType: Figure
Type: Statistician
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
birth: 1900-10-14
death: 1993-12-20
nationality: American
occupation: Statistician and management consultant
fields: Statistics, quality management
fig_biography: |-
  William Edwards Deming, born in Sioux City, Iowa, in 1900. He took a doctorate in mathematical physics at Yale in 1928 and worked for the United States government on sampling, including the 1940 census. Along the way he met Walter Shewhart, whose control charts and ideas about variation he spent the rest of his life teaching.

  In **1950** he was invited to lecture to Japanese engineers and managers. The prize for quality that Japanese industry founded the following year carries his name. His own country noticed him around 1980, when he was nearly eighty. *Out of the Crisis* came out in 1982, and he was still giving four-day seminars in the year he died.
fig_core_ideas: |-
  - **Most variation belongs to the system.** Only some of it has a special, findable cause, and treating the first kind like the second makes things worse: [[🧩 Common and special causes]].
  - **Do not blame the worker for the process.** The people inside a system did not design it. Management did.
  - **Improve in a loop**: [[🧭 Plan-Do-Study-Act]]. He insisted on *study*, not *check*, because the point is to learn something.
  - **Numerical targets without a method are wishes.**
fig_key_concepts:
  - "[[🧩 Common and special causes]]"
fig_timeline:
  - date: 1900-10-14
    text: Born in Sioux City, Iowa
  - date: 1928-01-01
    precision: year
    text: Doctorate in mathematical physics from Yale
  - date: 1950-01-01
    precision: year
    text: Lectures on statistical quality control in Japan
  - date: 1951-01-01
    precision: year
    text: The Deming Prize is established in Japan
  - date: 1982-01-01
    precision: year
    text: Out of the Crisis
  - date: 1993-12-20
    text: Dies in Washington, D.C.
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes: []
fig_pni:
  - "[[💎 The structure of a system explains more than the people in it]]"
fig_related_authors:
  - "[[🏛️ Donella Meadows]]"
  - "[[🏛️ Taiichi Ohno]]"
  - "[[🏛️ Ronald Fisher]]"
fig_personal_takeaways: |-
  I have not read a book of his. He reached me second-hand, through the autumn module and through [[🏛️ Taiichi Ohno]], whose company won the prize with Deming's name on it in 1965.

  The idea I use weekly is the split between the two kinds of variation. A carrier that is late on one Tuesday has told me nothing. **Reacting to noise is how a scorecard becomes unfair**, and it is the statistical half of [[💎 The structure of a system explains more than the people in it]].

  It is also the polite answer to "who is responsible for this" in an incident review.

  **What I still want to read.**

  - *Out of the Crisis*, or at least the fourteen points in his own words and not on a poster.
  - A clear account of the red bead demonstration.
  - Shewhart himself, since Deming always pointed back at him.
fig_related:
  - "[[🧠 Most problems are structure, not people]]"
  - "[[📂 Carrier Scorecards discovery]]"
Related_Files: []
syl-icon: 🔁
created: 2025-10-26
updated: 2025-11-30
demo: true
---

```sylvics-view
EntityDashboardHero
```
