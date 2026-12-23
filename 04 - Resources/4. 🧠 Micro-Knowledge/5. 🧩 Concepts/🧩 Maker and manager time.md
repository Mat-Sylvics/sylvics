---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - productivity
  - mental_model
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
  Two ways of using a day, from Paul Graham's essay [[📰 Maker's Schedule, Manager's Schedule]], which I re-read every January.

  - **Manager time** is cut into hours. A meeting is a matter of finding a free slot, and it costs one slot.
  - **Maker time** needs units of **half a day** at least. A meeting in the middle of an afternoon does not cost an hour. It breaks the afternoon into two pieces, each too short to start anything hard.

  The cost is invisible to the person who sends the invitation, because on their schedule it really was one hour.

  **Example from my week:** I am both, on different days. Tuesday to Thursday in the office is manager time and I do not fight it. Monday and Friday mornings at home are for specs and the newsletter, and since 20 January the calendar says so: [[📜 No meetings on Monday and Friday mornings]]. It holds about 70 percent of the time.

  **Often confused with:** deep work as a personality trait. This is about the **shape of the calendar**, not about discipline.

  Notes: [[📖 Graham on maker and manager time]]. Claim: [[💎 Makers need half days and managers need hours]].
Source:
  - "[[📰 Maker's Schedule, Manager's Schedule]]"
  - "[[📖 Graham on maker and manager time]]"
syl-icon: 🗓️
Dashboard_Prefix: CONCEPT
created: 2025-01-18
updated: 2025-07-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
