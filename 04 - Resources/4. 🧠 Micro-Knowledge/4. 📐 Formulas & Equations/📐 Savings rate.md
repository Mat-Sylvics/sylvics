---
Status: 🗂️ Library
ContentType: Micro-Knowledge
tags:
  - formula
  - math
  - money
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
  $$\text{savings rate} = \frac{\text{amount saved in the month}}{\text{net income in the month}}$$

  - **Saved**: what actually moved to the sabbatical fund that month. Not what was left over, not what I meant to move.
  - **Net income**: everything that arrived after tax: salary, the bonus, anything freelance.

  I count the fund only. The pension standing order and the monthly buffer transfer are on top and are not in the number, so the true figure is higher than the one I look at. I prefer it that way round.

  **Worked number.** An ordinary month: 900 moved, 4,150 net.

  - 900 / 4,150 = 0.217, so **about 22 percent**

  A month with a 400 transfer is under 10 percent, and the average is what matters. Over the year it has sat at roughly 21 to 22 percent.

  It is computed on the first sheet of the budget sheet and read during the [[🔹 Sunday money check]]. The reason it exists at all is [[🎯 Fill the sabbatical fund to 18,000 euros]].

  A personal log. Not advice to anyone, including me in other years.
Source: []
syl-icon: 💶
Dashboard_Prefix: FORMULA
created: 2025-04-12
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero
```
