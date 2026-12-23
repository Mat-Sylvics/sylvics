---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - framework
  - systems
  - operations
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
  Goldratt's procedure for improving a system that has a [[🧩 Bottleneck]]. It is the method the plant manager stumbles into over the course of [[📕 The Goal]].

  1. **Identify** the constraint. Look for the pile of waiting work.
  2. **Exploit** it. Get everything out of it as it stands: no idle time, no work on things that will be thrown away, nothing defective fed into it.
  3. **Subordinate** everything else to it. The other steps run at the constraint's pace, even if that leaves them idle.
  4. **Elevate** it. Only now spend money: more capacity, more people, a second machine.
  5. **Repeat.** The constraint has moved. Find it again, and do not let habit become the new one.

  **The order is the lesson.** Everyone wants to begin at step 4. Steps 2 and 3 are free and feel like doing less.

  **Use when:** work is visibly queueing in one place.

  **Not for:** a system whose constraint is a decision nobody will take. There is no pile in front of a decision.

  **In the launch:** step 1 took me until 9 February, and the answer was QA. Step 3 would have meant not starting design work that testing could not receive. I started it anyway.

  What I decided afterwards: [[💎 A bottleneck sets the pace for everything upstream of it]].
Source:
  - "[[📕 The Goal]]"
syl-icon: ⛓️
Dashboard_Prefix: FRAMEWORK
created: 2025-02-09
updated: 2025-06-18
demo: true
---

```sylvics-view
EntityDashboardHero
```
