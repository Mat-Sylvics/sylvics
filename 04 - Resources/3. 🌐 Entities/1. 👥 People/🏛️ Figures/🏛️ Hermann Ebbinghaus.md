---
tags:
  - figure
  - psychology
  - memory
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
birth: 1850-01-24
death: 1909-02-26
nationality: German
occupation: Psychologist
fields: Experimental psychology, memory
fig_biography: |-
  Born in Barmen in 1850. He studied philosophy, then spent several years travelling and tutoring before deciding that memory, which everyone assumed was beyond measurement, could be studied by experiment.

  He had no laboratory and no volunteers, so he used himself: [[💡 Ebbinghaus was his own only test subject]]. He made up lists of meaningless syllables, learned them to a fixed standard, and timed how long it took to relearn them after twenty minutes, an hour, a day, a month. The monograph came out in **1885**. He later held chairs at Breslau and Halle.
fig_core_ideas: |-
  - **Forgetting is steep, then shallow.** Most of what goes, goes in the first hours.
  - **Savings.** Relearning is quicker than first learning even when nothing can be recalled. The trace is there; it is just not reachable.
  - **Spread the repetitions out.** The same number of readings does more over several days than in one sitting.
  - **Meaning helps.** He chose nonsense on purpose, to measure the worst case.

  The tidy exponential I use, [[📐 Retention after t days]], is a later simplification and not his own equation. The formula note says so.
fig_key_concepts:
  - "[[🧩 Forgetting curve]]"
fig_timeline:
  - date: 1850-01-24
    text: Born in Barmen
  - date: 1879-01-01
    precision: year
    text: Begins the first series of experiments on himself
  - date: 1885-01-01
    precision: year
    text: Publishes the monograph on memory
  - date: 1894-01-01
    precision: year
    text: Takes a chair at Breslau
  - date: 1909-02-26
    text: Dies in Halle
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 Ebbinghaus on forgetting]]"
fig_pni:
  - "[[💎 Forgetting is fastest right after learning]]"
  - "[[💎 Notes should be written for the person who has forgotten everything]]"
fig_related_authors:
  - "[[🏛️ William James]]"
fig_personal_takeaways: |-
  A sample of one, which Hale would fail in an assignment, and the shape has held up for 140 years anyway.

  Two things changed because of him. I now reread a lecture note **the next morning**, not the next week, see [[💎 Forgetting is fastest right after learning]]. And I stopped trusting the feeling of having understood something on a Tuesday night.

  His syllables were the worst case. My notes mean something, so his curve is a floor for me, not a forecast.
fig_related:
  - "[[📐 Retention after t days]]"
  - "[[🧪 Spaced review of lecture notes]]"
Related_Files: []
syl-icon: 📉
created: 2025-04-26
updated: 2025-06-11
demo: true
---

```sylvics-view
EntityDashboardHero
```
