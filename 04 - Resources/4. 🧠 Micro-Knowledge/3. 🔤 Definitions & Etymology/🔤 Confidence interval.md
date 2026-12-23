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
Source Link: https://en.wikipedia.org/wiki/Confidence_interval
Definition_Details: |-
  A range worked out from a sample by a method that, used again and again on fresh samples, would capture the true value a stated share of the time: 95 percent, usually.

  The sentence I used to say, crossed out:

  ~~There is a 95 percent chance the true value is in this interval.~~

  The true value is fixed. It is in there or it is not. The 95 percent describes **the method**, not this one interval. [[📱 Statistics in a minute|A confidence interval is not what you think]] fixed that for me after [[🎓 Lecture 6 - Confidence intervals]], which I started a week behind. The chapter in [[📕 The Art of Statistics]] says the same, more patiently.

  **Origin:** the term is Jerzy Neyman's, from the 1930s. *Interval* is Latin *intervallum*, the space between ramparts.

  Why bother: [[💎 An interval is more honest than a point]].
Source:
  - "[[🎓 Lecture 6 - Confidence intervals]]"
  - "[[📕 The Art of Statistics]]"
syl-icon: ↔️
Dashboard_Prefix: DEFINITION
created: 2025-03-18
updated: 2025-05-08
demo: true
---

```sylvics-view
EntityDashboardHero
```
