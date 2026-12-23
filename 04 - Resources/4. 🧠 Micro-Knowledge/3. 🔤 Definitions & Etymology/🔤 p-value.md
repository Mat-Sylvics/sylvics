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
Source Link: https://doi.org/10.1080/00031305.2016.1154108
Definition_Details: |-
  The probability of getting data **at least as extreme** as what I observed, *if* the null hypothesis and the model's other assumptions were true. A small p says the data sit awkwardly with that assumption.

  From [[🎓 Lecture 8 - Hypothesis tests and what p means]], the week my midterm mark came back. [[🔬 The ASA Statement on p-Values]] is the document to reread before an exam.

  **Origin:** *p* for probability. The habit of treating 0.05 as a convenient line goes back to [[🏛️ Ronald Fisher]] in the 1920s, who offered it as a rule of thumb.

  Where it leads: [[💎 A significant result is not the same as a true one]]. I drilled this with the [[Statistics tutor prompt]] until I stopped saying the first wrong thing below.

  **Three things it is not**

  1. **Not** the probability that the null hypothesis is true.
  2. **Not** the probability that the result came about by chance alone.
  3. **Not** a measure of how large or how important the effect is. A tiny effect in a huge sample gets a tiny p.
Source:
  - "[[🎓 Lecture 8 - Hypothesis tests and what p means]]"
  - "[[🔬 The ASA Statement on p-Values]]"
syl-icon: 🎯
Dashboard_Prefix: DEFINITION
created: 2025-04-08
updated: 2025-06-09
demo: true
---

```sylvics-view
EntityDashboardHero
```
