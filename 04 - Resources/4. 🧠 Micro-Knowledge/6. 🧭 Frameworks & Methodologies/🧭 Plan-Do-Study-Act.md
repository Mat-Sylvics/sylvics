---
Status: 📥 Inbox
ContentType: Micro-Knowledge
Type:
tags:
  - framework
  - systems
  - quality
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🧭 0. Frameworks Masterpage]]"
Dashboard_Theme: Framework
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Frameworks.png
Header_Schema:
- color: '#14b8a6'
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
  - framework
  - productivity
  - systems
  - mental_model
  - strategy
  - decisions
  - discovery
  - editing
  - newsletter
  - operations
  - product
  - quality
  - risk
  - statistics
  - writing
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - framework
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
- color: '#14b8a6'
  icon: 🧭
  label: HOW IT WORKS
  key: Framework_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#14b8a6'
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
- color: '#14b8a6'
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
Framework_Details: |-
  The improvement cycle associated with Walter Shewhart and [[🏛️ W. Edwards Deming]]. A small, deliberate experiment on a process, repeated.

  1. **Plan.** State the change, and **write down what you predict will happen**. Decide what you will measure and for how long.
  2. **Do.** Make the change on a small scale. Note what went differently from the plan.
  3. **Study.** Compare the result with the prediction. The gap between the two is where the learning is.
  4. **Act.** Adopt the change, adjust it or drop it. Then go round again.

  Deming called it the Shewhart cycle and preferred *Study* to the *Check* of the better-known PDCA, on the grounds that checking suggests inspection and studying suggests learning.

  **Use when:** the process is stable enough that a change can be told apart from its ordinary wobble. That is the link to [[🧩 Common and special causes]]: without knowing the common-cause spread, step 3 cannot tell an effect from noise.

  **Not for:** emergencies, or a process nobody has measured yet. Measure first.

  **Where I am using it:** [[🧪 Report every metric with a range for a month]], from November. The plan, the prediction and the month's results live in that note. Here I keep only the cycle.

  > [!note]
  > The step I skip is the written prediction. Without it, *Study* turns into deciding afterwards that I expected this all along.
Source:
  - "[[🏛️ W. Edwards Deming]]"
syl-icon: 🔄
Dashboard_Prefix: FRAMEWORK
created: 2025-10-26
updated: 2025-12-11
demo: true
---

```sylvics-view
EntityDashboardHero
```
