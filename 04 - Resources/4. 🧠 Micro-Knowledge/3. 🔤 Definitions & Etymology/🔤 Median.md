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
Source Link: https://en.wikipedia.org/wiki/Median
Definition_Details: |-
  The middle value when everything is put in order: half the observations at or below it, half at or above. With an even count, the midpoint of the two in the middle. One enormous value drags a mean and leaves a median where it was.

  From [[🎓 Lecture 2 - Describing data without lying]]. I lost two marks on skew in [[📌 Statistics I - Quiz 1 - Describing data]] that same evening, so the lesson was timely. [[🎓 Lecture 1 - What a sample can tell you]] sets up why the summary matters at all.

  **Origin:** Latin *medianus*, in the middle, from *medius*.

  **Added 4 February:** this is why Rafael says *show me Tuesday*. An average resolution time describes no day he has ever worked. A typical Tuesday does. [[📌 Statistics I - Assignment 1 - Describing a dataset]] bans a lone average for the same reason.
Source:
  - "[[🎓 Lecture 2 - Describing data without lying]]"
syl-icon: 📍
Dashboard_Prefix: DEFINITION
created: 2025-01-28
updated: 2025-02-18
demo: true
---

```sylvics-view
EntityDashboardHero
```
