---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - operations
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
  In a **push** system each step makes what the plan says and sends it downstream whether or not anyone is ready for it. In a **pull** system a step makes only what the next step has just taken. Make what was taken, and nothing else.

  Ohno describes it in [[📕 Toyota Production System]] and says he took the idea from American supermarkets: the shelf is refilled because a customer emptied it. The signal that travels back upstream is a card, the [[🔤 Kanban]].

  - Push fails by **overproduction**, which he ranks as the worst waste because it hides the others.
  - Pull fails when the downstream step does not know what it needs.

  **Example from work:** the Exceptions Inbox pushes every row at a dispatcher because the system happens to know about it. Pull would be sending what they asked for, when they asked.

  **Often confused with:** just-in-time as *no stock at all*. Pull limits stock. It does not abolish it.

  Notes: [[📖 Ohno on waste and pull]]. My claim, with its condition: [[💎 Pull beats push when the downstream step knows more]].
Source:
  - "[[📕 Toyota Production System]]"
  - "[[📖 Ohno on waste and pull]]"
syl-icon: 🧲
Dashboard_Prefix: CONCEPT
created: 2025-10-19
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
