---
Status: 📥 Inbox
ContentType: Micro-Knowledge
Type:
tags:
  - culture
  - history
  - logistics
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[💡 0. Trivia Masterpage]]"
Dashboard_Theme: Trivia
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Trivia.png
Header_Schema:
- color: '#a855f7'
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
  - culture
  - history
  - science
  - geography
  - charts
  - computing
  - habit
  - logistics
  - medicine
  - memory
  - stoicism
  - systems
  - writing
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - culture
- color: '#e5e7eb'
  icon: 🌐
  label: Source Link
  key: Source Link
  type: url
  options: []
  formula: ''
  folder: ''
  hideZero: false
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
- color: '#a855f7'
  icon: 💡
  label: DETAILS
  key: Fact_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#a855f7'
  icon: 📚
  label: SOURCE
  key: Source
  type: vault_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#a855f7'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  notInText: true
Favorite: false
Source Link: https://en.wikipedia.org/wiki/Toyota_Production_System
Fact_Details: |-
  [[🏛️ Taiichi Ohno]] says in [[📕 Toyota Production System]] that the model for kanban was the **American supermarket** (my paraphrase). A shelf is restocked with what customers have just taken, no more. He turned that round for the factory: the later process goes to the earlier one and takes only what it needs, and the earlier one makes only enough to replace it.

  By his own account Toyota was already trying this in its machine shop in the early 1950s, before he had toured the United States in 1956 and stood in one.

  **Why I kept it:** a car plant copied a grocer.

  **So what?** Good ideas come from **the next industry over**. The principle is in [[🧩 Pull systems]]: make what was taken.

  At work the equivalent is a dispatcher asking for the next five exceptions when ready, not being handed 214 at 07:00.
Source:
  - "[[📕 Toyota Production System]]"
syl-icon: 🛒
Dashboard_Prefix: FACT
created: 2025-10-18
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
