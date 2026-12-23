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
Favorite: true
Source Link: https://en.wikipedia.org/wiki/Base_rate
Definition_Details: |-
  How often something happens in the relevant group **before** you look at the case in front of you. The starting frequency, ahead of any particular evidence.

  Ignoring it is the oldest mistake in [[🔬 Judgment under Uncertainty - Heuristics and Biases]]: a vivid description beats a dull percentage, and the percentage was the better guide. Taught in [[🎓 Lecture 3 - Probability and base rates]], in the worst week of my February. The taxi example in [[📱 Statistics in a minute|Base rates in sixty seconds]] is the one that stuck.

  **Origin:** *base* comes through Latin from Greek *basis*, a step or pedestal, the thing something stands on. *Rate* is from medieval Latin *rata*, as in *pro rata parte*, a reckoned share.

  Filed under [[02. 🎲 Decisions under Uncertainty]].

  **An example from my work.** A new flag lights up: *late at gate*. It looks urgent. The question that comes first is **how often exceptions of this type resolve themselves** with nobody touching them.

  If, say, nine in ten clear within the hour, then the flag on its own tells a dispatcher very little, and ranking it at the top teaches them to ignore the top. I had the alarm and no denominator. That is [[💎 A number without its base rate is a story]].
Source:
  - "[[🎓 Lecture 3 - Probability and base rates]]"
syl-icon: 🚕
Dashboard_Prefix: DEFINITION
created: 2025-02-11
updated: 2025-12-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
