---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - science
  - statistics
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🧩 0. Concepts Masterpage]]"
Dashboard_Theme: Concept
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Concepts.png
Header_Schema:
- color: '#10b981'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - 📥 Inbox
  - ⏳ Consuming
  - 🗂️ Library
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Topics
  key: tags
  type: multi_select
  options:
  - concept
  - psychology
  - philosophy
  - mental_model
  - science
  - design
  - economics
  - forecasting
  - health
  - learning
  - logistics
  - notes
  - operations
  - own_term
  - product
  - productivity
  - quality
  - sociology
  - statistics
  - systems
  - training
  - writing
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - concept
- color: '#e5e7eb'
  icon: ❤️
  label: Favorite
  key: Favorite
  type: favorite
  options: []
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
- color: '#10b981'
  icon: 🧩
  label: EXPLANATION
  key: Concept_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#10b981'
  icon: 📚
  label: SOURCE
  key: Source
  type: vault_links
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🕸️
  label: CONNECTIONS
  key: ''
  type: neural_network
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Favorite: true
Concept_Details: |-
  Two things move together, and it looks as if one drives the other, but a **third thing is driving both**. That third thing is the [[🔤 Confounder]]. Confounding is what you call the situation once it has fooled you.

  For a variable to confound it has to be connected to the supposed cause **and** to the outcome. Ice-cream sales and drownings rise together. Summer does both.

  What regression can and cannot do about it:

  - Put the confounder in the model and its share is separated out.
  - A regression only adjusts for what is in it. It has no opinion about what I forgot.
  - Only [[🧩 Randomisation]] deals with the confounders nobody thought of.

  **Example:** my project, [[📌 Statistics II - Project - What predicts vessel delay at Greywater]]. One variable I was proud of turned out to be standing in for the time of year. The vessel calls that scored high on it bunch in the stormy months, and so do the delays. [[Hana Kobayashi]] found it in an evening.

  **Often confused with:** plain coincidence, or reverse causation. Here the association is real. It is the explanation that is wrong.

  Taught in [[🎓 Lecture 13 - Confounding and what regression cannot tell you]], seven weeks before I needed it.

  **Caught in the wild**

  - **30 September:** Hale put up a tidy line from port data and asked what else changes with the calendar. Everything does.
  - **18 November:** Hana caught it in the project: my proud variable was the season. Refitted with month in the model and the effect shrank.
  - **25 November:** submitted the project with month in the model, and one paragraph listing what else I may have left out. It is the paragraph I trust most.
Source:
  - "[[🎓 Lecture 13 - Confounding and what regression cannot tell you]]"
  - "[[📕 The Art of Statistics]]"
syl-icon: 🌦️
Dashboard_Prefix: CONCEPT
created: 2025-09-30
updated: 2025-11-25
demo: true
---

```sylvics-view
EntityDashboardHero
```
