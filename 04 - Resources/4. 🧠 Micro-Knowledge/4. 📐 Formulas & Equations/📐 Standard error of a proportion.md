---
Status: 🗂️ Library
ContentType: Micro-Knowledge
tags:
  - formula
  - math
  - statistics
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
  $$SE(\hat{p}) = \sqrt{\frac{\hat{p}\,(1-\hat{p})}{n}}$$

  - **p̂**: the proportion observed in the sample
  - **n**: the number of independent observations
  - **SE**: how much p̂ would wobble from sample to sample if I could draw the sample again

  It is the spread of the *estimate*, not of the data. See [[🔤 Standard error]], where I have written that distinction out for the third time.

  **Worked number.** 214 dispatchers, of whom 62 percent did the thing being counted:

  - 0.62 × 0.38 = 0.2356
  - 0.2356 / 214 = 0.001101
  - square root: **0.033**, a little over three percentage points

  To halve that I would need four times as many dispatchers, 856, which Halden does not have lying about.

  The term p(1 − p) is largest at p = 0.5, so a proportion near the middle is the hardest to pin down. From [[🎓 Lecture 5 - Sampling distributions]], second attempt. First used in anger for [[📌 Present the triage test readout]].
Source:
  - "[[🎓 Lecture 5 - Sampling distributions]]"
syl-icon: 🎯
Dashboard_Prefix: FORMULA
created: 2025-03-04
updated: 2025-05-08
demo: true
---

```sylvics-view
EntityDashboardHero
```
