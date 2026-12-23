---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - psychology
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
Favorite: true
Concept_Details: |-
  The tendency to underestimate how long a piece of work will take, **even when you know that similar work has overrun before**. Kahneman and Tversky named it in 1979. The cause, as [[📕 Thinking, Fast and Slow]] tells it, is the **inside view**: you build the estimate from the plan in front of you, step by step, and each step looks reasonable.

  What the inside view leaves out is everything not yet imagined: the illness, the dependency, the load test.

  His own story is a textbook his team expected to finish in about two years. It took eight.

  **Example from work:** 18 February. The plan was sound and I could defend every line of it. We launched on 11 March.

  **Often confused with:** optimism or sandbagging. It survives in careful pessimists, because it is about *where the estimate comes from*, not mood. The cure is [[🧩 The outside view]].

  - Notes: [[📖 Kahneman on the planning fallacy]], written twelve days after the launch
  - The numbers behind it: [[📰 Why software projects take longer than you think]]
  - Company for the bad weeks: [[🎙️ Cautionary Tales]]
  - My claim: [[💎 My launch estimates ignore every launch I have seen]]
Source:
  - "[[📕 Thinking, Fast and Slow]]"
  - "[[📖 Kahneman on the planning fallacy]]"
syl-icon: 📅
Dashboard_Prefix: CONCEPT
created: 2025-03-23
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
