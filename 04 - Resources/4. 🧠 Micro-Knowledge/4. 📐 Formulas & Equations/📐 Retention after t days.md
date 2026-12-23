---
Status: 🗂️ Library
ContentType: Micro-Knowledge
tags:
  - formula
  - math
  - memory
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[📐 0. Formulas Masterpage]]"
Dashboard_Theme: Formula
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Formulas.png
Header_Schema:
- color: '#0ea5e9'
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
  - formula
  - physics
  - math
  - chemistry
  - decisions
  - memory
  - money
  - probability
  - queues
  - statistics
  - systems
  - training
  - work
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - formula
  - math
- color: '#e5e7eb'
  icon: 🏷️
  label: Category
  key: Type
  type: select
  options:
  - Equation
  - Theorem
  - Identity
  - Law
  formula: ''
  folder: ''
  hideZero: false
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
- color: '#0ea5e9'
  icon: 📐
  label: FORMULA
  key: Formula_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#0ea5e9'
  icon: 📚
  label: SOURCE
  key: Source
  type: vault_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#0ea5e9'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  notInText: true
Type: Equation
Favorite: false
Formula_Details: |-
  $$R = e^{-t/S}$$

  - **R**: the share of the material still retained, from 0 to 1
  - **t**: time since learning (I use days)
  - **S**: the stability of the memory, in the same unit as *t*; larger means slower forgetting

  This is the tidy exponential form that the spaced-repetition world uses for the [[🧩 Forgetting curve]]. **It is later than Ebbinghaus.** In [[🔬 Memory - A Contribution to Experimental Psychology]] [[🏛️ Hermann Ebbinghaus]] fitted his own results with a logarithmic expression for *savings*, the percentage of relearning effort spared:

  $$b = \frac{100\,k}{(\log t)^{c} + k}$$

  with *t* in minutes and constants of about k = 1.84 and c = 1.25 for his data. The exponential is a simplification that keeps the shape (steep, then flat) and drops the detail.

  **Two things the formula gives for free**

  - At t = S, R = 1/e, about **0.37**.
  - The half-life is S × ln 2, about **0.69 S**.

  **Worked number:** with S = 5 days, three days after a lecture R = e^(-0.6) ≈ **0.55**. After a week it is e^(-1.4) ≈ 0.25. A review that doubles S to 10 turns that week into e^(-0.7) ≈ 0.50, which is the entire argument for looking at Tuesday's notes again on Friday.

  > [!note] What I must not claim
  > S is not something I have measured for myself. The numbers above are illustrations of the curve's shape, not facts about my memory.
Source:
- '[[🔬 Memory - A Contribution to Experimental Psychology]]'
syl-icon: 🧠
Dashboard_Prefix: FORMULA
created: 2025-04-26
updated: 2025-06-01
demo: true
---

```sylvics-view
EntityDashboardHero
```
