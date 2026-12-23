---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - psychology
  - economics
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
  People weigh outcomes as **gains and losses from a reference point**, not as final amounts, and a loss counts for more than a gain of the same size. Kahneman and Tversky put it at the centre of [[🔬 Prospect Theory - An Analysis of Decision under Risk]] (1979). Later estimates say roughly twice as much, though the number moves with the stakes and the person.

  The reference point is the quiet part. Move it and the same outcome changes sign.

  **Example, from the pricing workshop on 11 April:**

  - A price rise is a loss measured from the current price. A new, larger package at a new price has nothing to be measured against.
  - Taking a feature out of a plan hurts more than its price suggests. Better to stop adding it to new plans.

  **Often confused with:** risk aversion. Someone facing a certain loss will often *take* a gamble to avoid it.

  Notes: [[📖 Kahneman and Tversky on losses]]. Two days after the workshop it explained me: [[💎 I fear a loss more than I want the same gain]]. Half-heard first on [[🎙️ Freakonomics Radio]] and [[🎙️ Hidden Brain]], which is how I knew the phrase years before I knew the paper.
Source:
  - "[[🔬 Prospect Theory - An Analysis of Decision under Risk]]"
  - "[[📖 Kahneman and Tversky on losses]]"
syl-icon: ⚖️
Dashboard_Prefix: CONCEPT
created: 2025-04-13
updated: 2025-12-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
