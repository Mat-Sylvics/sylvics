---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - mental_model
  - systems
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
Favorite: false
Concept_Details: |-
  Every feedback loop takes time to report back. While it is silent, the person acting sees no result and tends to act again, harder. When the results finally arrive they arrive stacked, and the system overshoots. A long delay in a balancing loop produces **oscillation** without anybody making a mistake.

  The everyday picture is a shower with a slow boiler: cold, so you turn it up, still cold, up again, then scalded.

  **Example:** training. Strength answers the work I did about **six weeks ago**, so week two of a new block always feels like nothing is happening, and that is exactly when I want to change the plan. The finger behaved the same way after March. *Feeling fine* was a report on last month.

  **Often confused with:** slowness. A slow system that reports honestly is easy. The trouble is the gap between acting and finding out.

  What I concluded from it: [[💎 Delays make a sensible reaction look like the wrong one]].

  Taught to me by Meadows in [[📕 Thinking in Systems]]; my notes on that part of the book are [[📖 Meadows on why systems surprise us]].
Source:
  - "[[📕 Thinking in Systems]]"
  - "[[📖 Meadows on why systems surprise us]]"
syl-icon: ⏳
Dashboard_Prefix: CONCEPT
created: 2025-01-19
updated: 2025-05-11
demo: true
---

```sylvics-view
EntityDashboardHero
```
