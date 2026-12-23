---
Status: 🗂️ Library
ContentType: Micro-Knowledge
tags:
  - formula
  - math
  - training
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
  $$\text{1RM} \approx w \left(1 + \frac{r}{30}\right)$$

  - **w**: the weight lifted, in kg
  - **r**: the number of clean repetitions done with it
  - **1RM**: the estimated most I could lift once

  The Epley estimate. It is a rule of thumb fitted to people in general, most trustworthy for sets of about two to ten reps, and vaguer the higher *r* goes. For a single rep it returns w × 1.033, which is already slightly wrong, so nobody uses it there.

  **Worked number.** January, [[🏋️ Back squat]], 72.5 kg for 5:

  - 72.5 × (1 + 5/30) = 72.5 × 1.1667 ≈ **84.6 kg**

  **Bram's opinion of it.** [[Bram Keller]] lets me write the number in the margin and will not let me believe it. In paraphrase: *an estimate is not a lift; the bar does not read spreadsheets.* He programmes [[📂 Three strength blocks]] off how the last set looked and what I report on [[The effort scale as Bram uses it]], and uses the formula only to check that a block is not drifting backwards.

  > [!note] The coincidence I am not allowed to enjoy
  > On 17 November I squatted 85 for one. The January estimate said 84.6. That is not the formula being right for ten months. In January I could not have squatted 84.6; I could squat 72.5 five times, which is a different skill.
Source: []
syl-icon: 🏋️
Dashboard_Prefix: FORMULA
created: 2025-01-06
updated: 2025-11-17
demo: true
---

```sylvics-view
EntityDashboardHero
```
