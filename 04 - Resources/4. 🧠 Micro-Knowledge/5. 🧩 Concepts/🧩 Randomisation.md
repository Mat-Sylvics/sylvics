---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - science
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
  Deciding **by chance** which units get the treatment and which do not. Not by convenience, not by who volunteered and not by the experimenter's judgment.

  Why it protects a comparison: anything that affects the outcome, including things nobody thought to measure, is spread across both groups in roughly equal amounts. The groups then differ systematically in one way only, the treatment, and a difference in results can be read as its effect. Chance also gives an honest basis for saying how large a difference could arise from the allocation alone.

  [[🏛️ Ronald Fisher]] made the argument in the 1920s from agricultural field trials, where the obvious method was to give the new fertiliser to the plots that looked suitable.

  **Example from work:** [[📌 Design the triage A-B test]]. The tempting design was to switch auto-triage on for the customers who had asked for it. Those are the keen ones, with tidier data. Any result would have been about keenness.

  **Often confused with:** a random *sample*, which is about who is in the study at all. Randomisation is about who gets what once they are in.

  Taught in [[🎓 Lecture 9 - A-B tests and their traps]], the most useful evening of the spring.
Source:
  - "[[🎓 Lecture 9 - A-B tests and their traps]]"
  - "[[📕 The Art of Statistics]]"
syl-icon: 🎰
Dashboard_Prefix: CONCEPT
created: 2025-04-15
updated: 2025-05-08
demo: true
---

```sylvics-view
EntityDashboardHero
```
