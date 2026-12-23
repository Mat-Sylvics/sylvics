---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - culture
  - history
  - systems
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
Source Link: https://en.wikipedia.org/wiki/Thinking_In_Systems:_A_Primer
Fact_Details: |-
  [[🏛️ Donella Meadows]] died in February **2001**. [[📕 Thinking in Systems]] came out in **2008**, edited by Diana Wright from a draft Meadows had written in the early 1990s and passed around among colleagues for years.

  So the book I read this month as a fresh primer is a manuscript its author never saw printed.

  **Why I kept it:** a draft in a drawer can still be finished by someone. It is also a mild warning about drawers.
Source:
- '[[📕 Thinking in Systems]]'
syl-icon: 📗
Dashboard_Prefix: FACT
created: 2025-01-24
updated: 2025-01-24
demo: true
---

```sylvics-view
EntityDashboardHero
```
