---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - psychology
  - design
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
  Working memory is what a person can hold in mind and use at one moment, and it is small. George Miller's 1956 paper, [[🔬 The Magical Number Seven, Plus or Minus Two]], is where the famous seven comes from. Two things I had wrong about it for years:

  - He was counting **chunks**, not items. A phone number is ten digits or three groups.
  - He was half joking about the number. Later work puts the span nearer **four** chunks for most material.

  The way to stretch the limit is **recoding**: packing items into larger meaningful units. The limit on the number of units does not move.

  **Example from work, and why 214 exceptions is not a list:** in Rotterdam a dispatcher had 214 open exceptions before nine. Nobody reads 214 of anything. They read the top of the screen and carry an anxious feeling about the remainder. That is where [[🔍 Exceptions digest by e-mail]] comes from: five things at 07:00.

  **Often confused with:** short-term memory as a store. Working memory is the store plus the work being done on it.

  Notes: [[📖 Miller on the limits of working memory]]. Claim: [[💎 Working memory holds a handful of things so the list must hold the rest]].
Source:
  - "[[🔬 The Magical Number Seven, Plus or Minus Two]]"
  - "[[📖 Miller on the limits of working memory]]"
syl-icon: 🧠
Dashboard_Prefix: CONCEPT
created: 2025-08-03
updated: 2025-11-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
