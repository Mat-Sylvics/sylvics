---
Status: 📥 Inbox
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - logistics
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
  Small changes in what customers buy turn into large swings in orders further up the supply chain: shop, wholesaler, distributor, factory. Each stage sees only the orders of the stage below, forecasts from them, adds a margin for safety and passes the padded number on.

  The name comes from [[🔬 Information Distortion in a Supply Chain - The Bullwhip Effect]] (1997), which gives **four causes**:

  1. Demand signal processing: forecasting from orders, not from sales
  2. Rationing and shortage gaming
  3. Order batching
  4. Price fluctuations

  Nobody in the chain is being stupid. That is the point. The mechanism is forty years older than the name: [[🔬 Industrial Dynamics - A Major Breakthrough for Decision Makers]], which [[Yusuf Demir]] sent me.

  **Example from work:** a customer says *a few carriers were late*. Support writes *carrier delays*. By the time it reaches the roadmap it is *customers are furious about carriers*. Same whip, made of adjectives.

  **Often confused with:** seasonality, which is real demand moving.

  Notes: [[📖 Lee, Padmanabhan and Whang on the bullwhip effect]]. Claim: [[💎 Demand swings grow as they travel away from the customer]]. The shipping episodes of [[🎙️ Odd Lots]] are where I first heard the word said aloud.
Source:
  - "[[🔬 Information Distortion in a Supply Chain - The Bullwhip Effect]]"
  - "[[📖 Lee, Padmanabhan and Whang on the bullwhip effect]]"
syl-icon: 🌊
Dashboard_Prefix: CONCEPT
created: 2025-11-02
updated: 2025-11-09
demo: true
---

```sylvics-view
EntityDashboardHero
```
