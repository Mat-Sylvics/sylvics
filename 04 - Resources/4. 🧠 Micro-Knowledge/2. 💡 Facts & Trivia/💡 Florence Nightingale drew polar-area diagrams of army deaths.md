---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - culture
  - history
  - science
  - charts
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
Source Link: https://en.wikipedia.org/wiki/Florence_Nightingale
Fact_Details: |-
  After the Crimean War, [[🏛️ Florence Nightingale]] published her *Diagram of the Causes of Mortality in the Army in the East* (1858), prepared with the statistician William Farr. Each month is a wedge measured from the centre, and its **area** stands for the number of deaths. Blue wedges are deaths from preventable disease, red from wounds, black from all other causes.

  The blue dwarfs the red. Most of the soldiers who died in the hospitals of that war died of disease, not of battle, and the wedges shrink after the sanitary reforms of spring 1855.

  **Why I kept it:** [[Adaeze Nwosu]] showed it to me in the break at college, on her phone, as the chart she wishes her hospital's dashboards would learn from.

  **So what?** She did not draw the deaths. She drew **two causes of death side by side**, and the comparison did the persuading. That is the claim in [[💎 Evidence persuades when it compares]].

  For my own charts: one number alone asks to be believed. Two numbers next to each other ask to be explained.
Source:
  - "[[Adaeze Nwosu]]"
syl-icon: 🌹
Dashboard_Prefix: FACT
created: 2025-06-07
updated: 2025-06-22
demo: true
---

```sylvics-view
EntityDashboardHero
```
