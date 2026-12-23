---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - psychology
  - statistics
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
  Judging how likely something is from how well the case in front of you fits a picture, while ignoring how common that kind of thing is to begin with. The [[🔤 Base rate]] is the prior frequency, and it usually carries most of the information.

  In [[🔬 Judgment under Uncertainty - Heuristics and Biases]] people given a short personality sketch guessed a man's profession from the sketch alone. Told how many of each profession were in the group, they still guessed from the sketch. A vivid description beats a dull number almost every time.

  **Example from work:** every launch estimate I have ever given. I looked at the plan, found it convincing and named a date. I never once asked how often a Halden launch arrives on its first date, and I had the answer in my own calendar.

  **Often confused with:** ignoring evidence. It is the opposite fault: too much weight on the specific evidence and none on the background.

  Notes: [[📖 Tversky and Kahneman on heuristics]]. What I decided: [[💎 A number without its base rate is a story]].
Source:
  - "[[🔬 Judgment under Uncertainty - Heuristics and Biases]]"
  - "[[📖 Tversky and Kahneman on heuristics]]"
syl-icon: 📉
Dashboard_Prefix: CONCEPT
created: 2025-02-16
updated: 2025-03-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
