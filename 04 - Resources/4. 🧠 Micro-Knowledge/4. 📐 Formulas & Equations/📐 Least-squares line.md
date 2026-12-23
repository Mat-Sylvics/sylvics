---
Status: ⏳ Consuming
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
  - color: "#0ea5e9"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ Consuming
      - 🗂️ Library
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
    hideValues:
      - formula
      - math
  - color: "#e5e7eb"
    icon: 🏷️
    label: Category
    key: Type
    type: select
    options:
      - Equation
      - Theorem
      - Identity
      - Law
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ❤️
    label: Favorite
    key: Favorite
    type: favorite
    options: []
    formula: ""
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#0ea5e9"
    icon: 📐
    label: FORMULA
    key: Formula_Details
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#0ea5e9"
    icon: 📚
    label: SOURCE
    key: Source
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#0ea5e9"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    notInText: true
Type: Equation
Favorite: false
Formula_Details: |-
  $$\hat{y} = a + b\,x \qquad b = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^{2}} \qquad a = \bar{y} - b\,\bar{x}$$

  - **b**: the slope, the average change in *y* for one more unit of *x*
  - **a**: the intercept, the predicted *y* when *x* is zero (often a value nobody has ever observed)
  - **x̄, ȳ**: the two means; the line always passes through the point (x̄, ȳ)

  The same slope can be written b = r × s_y / s_x, the correlation times the ratio of the two standard deviations. *Least squares* means this is the line that makes the sum of squared vertical misses as small as it can be.

  **Worked number.** Five points I keep for checking my hand arithmetic: x = 1, 2, 3, 4, 5 and y = 2, 4, 5, 4, 5. Means 3 and 4. The top sum is 6, the bottom sum is 10, so **b = 0.6** and **a = 4 − 0.6 × 3 = 2.2**.

  **What the slope does not mean**

  - It does not say that *changing* x by one will move y by b. It describes the units I have, not what would happen if I intervened.
  - It says nothing outside the range of x I observed.
  - It is an average. Individual points sit above and below it, sometimes a long way.

  From [[🎓 Lecture 12 - Fitting a line]]. Explaining exactly this to a non-statistician was the brief of [[📌 Statistics II - Assignment 3 - A regression you can explain]], written with a cold and marked accordingly.
Source:
  - "[[🎓 Lecture 12 - Fitting a line]]"
syl-icon: 📈
Dashboard_Prefix: FORMULA
created: 2025-09-23
updated: 2025-10-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
