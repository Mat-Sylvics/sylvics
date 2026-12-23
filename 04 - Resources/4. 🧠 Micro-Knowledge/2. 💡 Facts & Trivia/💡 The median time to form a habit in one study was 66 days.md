---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - culture
  - science
  - habit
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
Source Link: https://doi.org/10.1002/ejsp.674
Fact_Details: |-
  In a 2010 study by Phillippa Lally and colleagues at University College London, 96 volunteers each chose one small daily behaviour and reported for twelve weeks how automatic it felt. For those whose data fitted the model, the **median** time to reach a plateau of automaticity was **66 days**.

  The number everyone repeats is the 66. The real finding is the spread: **18 to 254 days**, depending on the person and the behaviour. The study also found that missing a single day did not noticeably damage the process.

  **Why I kept it:** *three weeks* is folklore and *66 days* is a midpoint, not a promise. I plan for months now: [[💎 A habit takes months and not three weeks]]. My reading notes are in [[📖 Lally on how long a habit takes]].

  **What the number cannot carry**

  - One study, 96 people, self-reported.
  - A median: half the participants took **longer**.
  - The upper figures are extrapolated from fitted curves, since the study itself ran for 84 days.
  - Drinking a glass of water became automatic much sooner than exercise did.

  **Where I found it:** [[🔬 How are habits formed - Modelling habit formation in the real world]].
Source:
  - "[[🔬 How are habits formed - Modelling habit formation in the real world]]"
  - "[[📖 Lally on how long a habit takes]]"
syl-icon: 📆
Dashboard_Prefix: FACT
created: 2025-03-02
updated: 2025-03-24
demo: true
---

```sylvics-view
EntityDashboardHero
```
