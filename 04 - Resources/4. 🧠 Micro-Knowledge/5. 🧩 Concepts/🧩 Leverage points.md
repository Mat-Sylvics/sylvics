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
Favorite: true
Concept_Details: |-
  Places in a system where a small push produces a large change in behaviour. Donella Meadows listed twelve of them in [[📰 Leverage Points - Places to Intervene in a System]], ranked from least to most effective.

  The ranking is the lesson, because it runs against instinct:

  - **Weakest:** numbers. Budgets, rates, targets, dates. Nearly all the arguing happens here.
  - **Middle:** the sizes of buffers, the lengths of delays, the strength of feedback loops, and who has access to what information.
  - **Strongest:** the rules, the power to change the rules, the goal of the system, and the assumptions the goal came from.

  She adds a warning: people often find the right lever and push it the wrong way.

  **Example from work:** all of January went on a launch date, which is a parameter. The one change that altered behaviour was showing people the exception count per dispatcher on an ordinary Tuesday, which is an information flow.

  **Often confused with:** quick wins. High leverage is rarely quick, and the top of the list is mostly out of a product manager's reach.

  I cannot hold twelve in my head, so the working version is [[🧭 Leverage points as a ladder]]. Notes: [[📖 Meadows on leverage points]]. Claim: [[💎 Changing a parameter is the weakest way to change a system]].
Source:
  - "[[📰 Leverage Points - Places to Intervene in a System]]"
  - "[[📖 Meadows on leverage points]]"
syl-icon: 🪜
Dashboard_Prefix: CONCEPT
created: 2025-01-26
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
