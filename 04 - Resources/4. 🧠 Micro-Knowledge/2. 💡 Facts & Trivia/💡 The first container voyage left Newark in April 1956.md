---
Status: 🗂️ Library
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
Favorite: true
Source Link: https://en.wikipedia.org/wiki/SS_Ideal_X
Fact_Details: |-
  On **26 April 1956** the *Ideal-X*, a converted wartime tanker, sailed from Newark, New Jersey, for Houston with 58 truck trailer bodies lashed to a deck built for the purpose. The trucking entrepreneur Malcom McLean was behind it.

  This is the voyage Marc Levinson uses to open the story in [[📕 The Box]] (my paraphrase, not his words). His point is that the steel box itself was the least of it. Cranes, ports, ships, lorries, contracts and labour agreements all had to be remade around one agreed size before the saving arrived.

  **Why I kept it:** read in Lisbon, in sight of a container terminal. My whole industry is younger than my mother.

  **Where I found it:** [[📕 The Box]], with my notes in [[📖 Levinson on the container]]. What it led to is [[💎 Standardising the boring part is what frees the interesting part]].
Source:
  - "[[📕 The Box]]"
  - "[[📖 Levinson on the container]]"
syl-icon: 🚢
Dashboard_Prefix: FACT
created: 2025-05-20
updated: 2025-05-25
demo: true
---

```sylvics-view
EntityDashboardHero
```
