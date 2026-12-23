---
Status: 🗂️ Library
ContentType: Micro-Knowledge
tags:
  - formula
  - math
  - statistics
  - work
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
Favorite: true
Formula_Details: |-
  $$n = \frac{(z_{1-\alpha/2} + z_{1-\beta})^{2}\,\big[p_1(1-p_1) + p_2(1-p_2)\big]}{(p_1 - p_2)^{2}}$$

  *n* is the number needed **in each group**.

  - **p₁**: the proportion I expect in the control group (the baseline)
  - **p₂**: the proportion in the treatment group if the smallest difference worth acting on is real
  - **z₁₋α/₂**: 1.96 for a two-sided test at the 5 percent level
  - **z₁₋β**: 0.84 for 80 percent power, 1.28 for 90 percent

  With the usual 5 percent and 80 percent, the first bracket is (1.96 + 0.84)² ≈ **7.85**, which is the only number in here worth memorising.

  **What it says in words:** the sample grows with the *square* of how small a difference I want to see. Halve the difference, quadruple the test.

  It is the standard normal approximation. It assumes independent observations, equal group sizes and one look at the data at the end. The material is in [[🎓 Lecture 10 - Power, sample size and stopping early]], which arrived six weeks after I needed it.

  The arithmetic lives in my [[A-B test sample size sheet]] and, since the middle of April, in the [[Sample size calculator script]], where the assumptions sit at the top and not in cell F14.

  **Worked example**

  **From [[📌 Design the triage A-B test]], 2 April.** For sizing I turned the outcome into a yes or no: *was the exception triaged within thirty minutes*.

  - Baseline on the sheet: p₁ = **0.60**
  - Smallest difference worth acting on: ten points, so p₂ = **0.70**
  - Variance term: 0.60 × 0.40 + 0.70 × 0.30 = 0.24 + 0.21 = **0.45**
  - Difference squared: 0.10² = **0.01**
  - n = 7.85 × 0.45 / 0.01 ≈ 353.2, rounded **up** to **354 per group**

  Had I asked for five points (p₂ = 0.65), the same sum gives 7.85 × 0.4675 / 0.0025 ≈ **1,468 per group**. Four times the test for half the difference, as promised.

  > [!note] The catch I walked into
  > 354 exceptions arrive before lunch. But exceptions handled by the same dispatcher at the same depot are not independent, so the honest unit is closer to the dispatcher than to the exception, and the real test had to run far longer than this number suggests. The formula is right. My first choice of *n* was not.
Source:
  - "[[🎓 Lecture 10 - Power, sample size and stopping early]]"
syl-icon: ⚖️
Dashboard_Prefix: FORMULA
created: 2025-04-02
updated: 2025-05-13
demo: true
---

```sylvics-view
EntityDashboardHero
```
