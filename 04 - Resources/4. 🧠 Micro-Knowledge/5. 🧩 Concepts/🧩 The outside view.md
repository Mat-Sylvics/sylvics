---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - mental_model
  - forecasting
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
  Estimating from **how things like this usually go**, before looking at the details of this one. The method is sometimes called reference class forecasting:

  1. Name the **reference class**: projects of this kind, at this size, in this place.
  2. Find its record: how long they took, how often they failed.
  3. Start from that record. Adjust for the particular case only where there is a reason you could defend to a stranger.

  It is the correction for the [[🧩 Planning fallacy]], and it comes from the same chapters of [[📕 Thinking, Fast and Slow]]. My notes: [[📖 Kahneman on the planning fallacy]].

  **Often confused with:** pessimism. It is not a mood. It is a different source of data. It also has a real weakness: choosing the reference class is a judgment, and a careless choice returns a confident wrong answer.

  **Where I have seen it**

  **Halden's last eight launches.** On 23 March I listed them against their first announced dates. I had been at the company for all of them.

  - Average: **six weeks late**.
  - Mine: **three weeks late**, and I had spent February feeling like the first person it had ever happened to.

  The conclusion is its own note, [[💎 My launch estimates ignore every launch I have seen]].

  Since then every date I give has the record of similar work beside it. When there is no record I call the estimate a guess, in that word, which is less popular than a date.
Source:
  - "[[📕 Thinking, Fast and Slow]]"
  - "[[📖 Kahneman on the planning fallacy]]"
syl-icon: 🔭
Dashboard_Prefix: CONCEPT
created: 2025-03-23
updated: 2025-09-26
demo: true
---

```sylvics-view
EntityDashboardHero
```
