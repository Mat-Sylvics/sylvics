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
Source Link: https://en.wikipedia.org/wiki/Power_(statistics)
Definition_Details: |-
  The chance that a test will **detect an effect that is really there**. One minus the probability of missing it, written 1 − β. It rises with sample size and with the size of the effect, and falls when the data are noisy.

  By convention people aim for 80 percent, which still means one real effect in five goes unseen.

  From [[🎓 Lecture 10 - Power, sample size and stopping early]]. I had already used it without the word: [[📌 Design the triage A-B test]] was the first test I sized myself, in the [[A-B test sample size sheet]].

  **Origin:** the concept is Jerzy Neyman and Egon Pearson's, from their work on testing in the 1930s. *Power* comes through Anglo-French from Latin *posse*, to be able.

  **In one line:** an underpowered test that finds nothing has told me nothing.
Source:
  - "[[🎓 Lecture 10 - Power, sample size and stopping early]]"
syl-icon: 🔋
Dashboard_Prefix: DEFINITION
created: 2025-05-13
updated: 2025-05-13
demo: true
---

```sylvics-view
EntityDashboardHero
```
