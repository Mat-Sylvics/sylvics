---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - sociology
  - mental_model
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
  A **strong tie** is someone you see often and know well. A **weak tie** is an acquaintance. Mark Granovetter's argument in [[🔬 The Strength of Weak Ties]] (1973) is that weak ties do a job strong ones cannot: they act as **bridges**.

  The reasoning is about overlap. My close friends mostly know each other and hear what I hear. An acquaintance moves in a different circle, so what they tell me is likely to be new. In his study of people who had recently changed jobs, most who heard of the job through a contact heard it from someone they saw only occasionally or rarely.

  **Example from work:** the people who know my work best are four engineers and a designer. The people who decide about a group role have mostly heard of it second hand. The news about me was not travelling, because all my ties at Halden are strong ones in one corner of the building.

  **Often confused with:** networking as a virtue, or the idea that acquaintances matter more than friends. Weak ties carry **news**. They do not carry trust, or soup.

  Notes: [[📖 Granovetter on weak ties]]. A seed of a claim: [[💎 Weak ties carry the news that close friends cannot]].
Source:
  - "[[🔬 The Strength of Weak Ties]]"
  - "[[📖 Granovetter on weak ties]]"
syl-icon: 🕸️
Dashboard_Prefix: CONCEPT
created: 2025-08-10
updated: 2025-09-26
demo: true
---

```sylvics-view
EntityDashboardHero
```
