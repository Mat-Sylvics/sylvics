---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - psychology
  - learning
  - spaced-repetition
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
  Memory for something newly learned drops **steeply at first and then levels off**. Hermann Ebbinghaus measured it on himself in the 1880s with lists of nonsense syllables, using what he called *savings*: how much less time it took to relearn a list than to learn it the first time. The report is [[🔬 Memory - A Contribution to Experimental Psychology]].

  **What spacing does to it.** Each review lifts retention back up, and the decline after it is gentler than the one before. Reviews spread over days beat the same minutes spent in one sitting. The cheap moment is just after the steep part, before the thing has to be learned again from nothing.

  **Example:** lecture notes. By Friday I could reproduce perhaps three points of Tuesday's lecture. From 28 April I went back to each set on a schedule, for the six weeks before the final, which is [[🧪 Spaced review of lecture notes]].

  **Often confused with:** the learning curve, which is about getting faster with practice. Also with a law: his syllables were meaningless on purpose, so his curve is close to the worst case.

  - Notes: [[📖 Ebbinghaus on forgetting]]
  - Claim: [[💎 Forgetting is fastest right after learning]]
  - The tidy later equation: [[📐 Retention after t days]]
  - Where I first met spacing: [[00. Learning How to Learn Hub]]
Source:
  - "[[🔬 Memory - A Contribution to Experimental Psychology]]"
  - "[[📖 Ebbinghaus on forgetting]]"
syl-icon: 📉
Dashboard_Prefix: CONCEPT
created: 2025-04-26
updated: 2025-06-10
demo: true
---

```sylvics-view
EntityDashboardHero
```
