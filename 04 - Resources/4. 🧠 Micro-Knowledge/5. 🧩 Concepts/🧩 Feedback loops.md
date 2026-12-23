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
  A feedback loop exists when the level of a stock changes the flows into or out of that same stock. Two kinds, from chapter one of [[📕 Thinking in Systems]] (my notes: [[📖 Meadows on stocks, flows and delays]]):

  - **Balancing (B):** pushes the stock towards a goal and resists change. A thermostat. Hunger. A team that slows down when the review queue is full.
  - **Reinforcing (R):** more leads to more. Interest on savings. Readers who recommend a newsletter to other readers. Also panic.

  **Example from work:** more exceptions on the screen means each one gets less attention, so fewer are closed properly, so more reopen. That is a reinforcing loop wearing a balancing loop's uniform.

  **Often confused with:** *feedback* in the sense of comments on a draft. A loop needs the result to come back and change the cause.

  I draw them with the marks in [[Feedback loop symbols]]. Knowing the loops is not the same as steering them: [[💎 I can listen to a system but I cannot control it]].
Source:
  - "[[📕 Thinking in Systems]]"
  - "[[📖 Meadows on stocks, flows and delays]]"
syl-icon: 🔁
Dashboard_Prefix: CONCEPT
created: 2025-01-12
updated: 2025-01-26
demo: true
---

```sylvics-view
EntityDashboardHero
```
