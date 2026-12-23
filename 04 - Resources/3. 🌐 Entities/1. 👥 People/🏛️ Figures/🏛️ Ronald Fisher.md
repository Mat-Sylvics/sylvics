---
tags:
  - figure
  - statistics
  - experiments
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
birth: 1890-02-17
death: 1962-07-29
nationality: English
occupation: Statistician and geneticist
fields: Statistics, experimental design, population genetics
fig_biography: |-
  Born in London in 1890 and educated at Cambridge. In 1919 he took a job at the Rothamsted agricultural research station, where decades of crop records were waiting for someone to make sense of them. In fourteen years there he worked out much of what a statistics course now teaches: the analysis of variance, the design of experiments, and the routine use of significance tests. *Statistical Methods for Research Workers* (1925) and *The Design of Experiments* (1935) carried the methods into every laboratory.

  He was also one of the founders of population genetics. He held chairs in London and then Cambridge, was knighted in 1952, and died in Adelaide in 1962.

  > [!note] Stated plainly
  > Fisher held and promoted eugenic views throughout his adult life. His London chair was a professorship of eugenics. In the 1950s he also publicly disputed the evidence that smoking causes lung cancer. I record these as facts about the man; the methods are judged on their own evidence.
fig_core_ideas: |-
  - **Randomise.** Let chance decide who gets the treatment, so that nothing you failed to think of can line up with it: [[🧩 Randomisation]].
  - **Plan the analysis before the experiment**, not after the data arrive.
  - **A p-value measures surprise under an assumption.** How often would data at least this extreme turn up if there were no effect at all: [[🔤 p-value]].
  - **Split the variation into its sources** and compare them. That is the analysis of variance.

  The 0.05 line comes from a convenience in his 1925 book. He did not mean it as a law, and [[🔬 The ASA Statement on p-Values]] is ninety years of people having to say so.
fig_key_concepts:
  - "[[🧩 Randomisation]]"
  - "[[🧩 Confounding]]"
fig_timeline:
  - date: 1890-02-17
    text: Born in London
  - date: 1919-01-01
    precision: year
    text: Joins Rothamsted Experimental Station
  - date: 1925-01-01
    precision: year
    text: Statistical Methods for Research Workers
  - date: 1930-01-01
    precision: year
    text: The Genetical Theory of Natural Selection
  - date: 1933-01-01
    precision: year
    text: Takes the chair of eugenics at University College London
  - date: 1935-01-01
    precision: year
    text: The Design of Experiments
  - date: 1952-01-01
    precision: year
    text: Knighted
  - date: 1962-07-29
    text: Dies in Adelaide
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Figures - Hall of Busts.png
Dashboard_Header_Color: "#f59e0b"
fig_literature_notes:
  - "[[📖 Wasserstein and Lazar on p-values]]"
fig_pni:
  - "[[💎 A significant result is not the same as a true one]]"
fig_related_authors:
  - "[[🏛️ Francis Bacon]]"
  - "[[🏛️ W. Edwards Deming]]"
  - "[[🏛️ Florence Nightingale]]"
fig_personal_takeaways: |-
  Almost every lecture in [[00. Statistics for Product Decisions I Hub]] has him somewhere under the floorboards. Hale mentions the name without ceremony and moves on, which I think is the right way to do it.

  What I use is **randomisation**. The triage test in May was only worth presenting because customers were assigned by chance; without that, the 18 percent would have been a story about which customers we happened to pick.

  The paper filed under his name here is not by him. It is the 2016 statement about how his best-known tool gets misread, and it is the more useful thing to have read before an exam.
fig_related:
  - "[[🔤 p-value]]"
  - "[[🎓 Lecture 8 - Hypothesis tests and what p means]]"
  - "[[🎓 Lecture 9 - A-B tests and their traps]]"
  - "[[00. Statistics for Product Decisions I Hub]]"
  - "[[🎬 Is Most Published Research Wrong]]"
Related_Files: []
syl-icon: 🎲
created: 2025-05-10
updated: 2025-12-09
demo: true
---

```sylvics-view
EntityDashboardHero
```
