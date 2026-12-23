---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - etymology
  - definition
  - statistics
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🔤 0. Etymology Masterpage]]"
Dashboard_Theme: Definition
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Etymology.png
Header_Schema:
- color: '#eab308'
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
  - etymology
  - definition
  - decisions
  - engineering
  - logistics
  - statistics
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - etymology
  - definition
- color: '#e5e7eb'
  icon: 🌐
  label: Source Link
  key: Source Link
  type: url
  options: []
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
- color: '#eab308'
  icon: 🔤
  label: DEFINITION AND ORIGIN
  key: Definition_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#eab308'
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
- color: '#eab308'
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
Favorite: false
Source Link: https://en.wikipedia.org/wiki/Standard_error
Definition_Details: |-
  The standard deviation of an **estimate**, not of the data. If I took the same size of sample again and again and worked out the mean each time, the standard error is how much those means would scatter.

  - **Standard deviation:** how much individual values vary.
  - **Standard error:** how much my *summary* of them would vary from sample to sample.

  They are not the same thing, however often I say one for the other. The second shrinks as the sample grows, with the square root of n; the first does not shrink at all.

  From [[🎓 Lecture 5 - Sampling distributions]], the idea that took me two attempts. It only became a thing I could see while doing [[📌 Statistics I - Problem set 2 - Sampling distributions by simulation]] on the tram. The version for percentages is [[📐 Standard error of a proportion]].

  **Origin:** *error* is from Latin *errare*, to wander, with no blame attached. The term is usually traced to the statistician Udny Yule in 1897, a few years after Karl Pearson named the standard deviation.

  **An example from my work.** If 50 of 100 sampled dispatchers say they open the inbox first thing, the standard error of that 50 percent is the square root of 0.5 × 0.5 ÷ 100, which is **0.05**: five points.

  So the honest slide says *about 50 percent, give or take ten*, and the dishonest one says *half of all dispatchers*. Quadrupling the sample to 400 only halves the error.
Source:
  - "[[🎓 Lecture 5 - Sampling distributions]]"
syl-icon: 📏
Dashboard_Prefix: DEFINITION
created: 2025-03-04
updated: 2025-03-25
demo: true
---

```sylvics-view
EntityDashboardHero
```
