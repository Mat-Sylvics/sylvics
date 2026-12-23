---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - etymology
  - definition
  - statistics
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🔤 0. Etymology Masterpage]]"
Dashboard_Theme: Definition
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Etymology.png
Header_Schema:
- color: '#eab308'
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
  - etymology
  - definition
  - decisions
  - engineering
  - logistics
  - statistics
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - etymology
  - definition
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
- color: '#eab308'
  icon: 🔤
  label: DEFINITION AND ORIGIN
  key: Definition_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#eab308'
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
- color: '#eab308'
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
Source Link: https://en.wikipedia.org/wiki/Confounding
Definition_Details: |-
  A third variable that influences both the thing I think is the cause and the thing I think is the effect, so that the two move together without one driving the other.

  From [[🎓 Lecture 13 - Confounding and what regression cannot tell you]]. A regression will report the association with a straight face. It cannot tell me what I left out.

  **Origin:** Latin *confundere*, to pour together, from *con* (together) and *fundere* (to pour). Two effects poured into one glass.

  **An example from my work, added 18 November.** In [[📌 Statistics II - Project - What predicts vessel delay at Greywater]] one of my predictors looked as if it explained delay. [[Hana Kobayashi]] read the draft and asked what time of year those rows came from.

  The time of year was moving both: the predictor and the delays. Once it was in the model the neat effect shrank to something I could not distinguish from nothing. I had been warned in September and walked into it in November anyway.
Source:
  - "[[🎓 Lecture 13 - Confounding and what regression cannot tell you]]"
syl-icon: 🫗
Dashboard_Prefix: DEFINITION
created: 2025-09-30
updated: 2025-11-18
demo: true
---

```sylvics-view
EntityDashboardHero
```
