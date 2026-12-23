---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - framework
  - productivity
  - systems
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
Favorite: true
Framework_Details: |-
  My own procedure. Four steps, always in this order, each answered in sentences in the weekly note.

  1. **Collect.** Read the seven daily notes. What happened, without judging it yet.
  2. **Compare with the plan.** What did I say on Monday that this week was for? Was it?
  3. **Name one pattern.** One thing that happened more than once. A person, a time of day, an excuse.
  4. **Change one thing.** One, with a day attached. Then write Monday's first task.

  **Use when:** Sunday evening, at about 18:15, for 25 minutes. It runs after [[🔹 Sunday money check]], because the week's spending is part of what happened, and before the call with Ines at about seven, which gives it a hard stop.

  **How:** I read the four prompts aloud from [[Weekly review script]]. A question I only look at gets a nod. A question I hear gets an answer.

  > [!note] Why only one change
  > Three changes is a new system, and I am not allowed a new system. The better weeks of the year each began with one.

  Seen from further off it is a control loop with a seven-day delay: sense, compare, adjust. That thought is parked as [[🔍 The weekly review as a control loop]].

  **When not to use it**

  - **Not for planning a quarter.** It looks back seven days and forward seven. A quarter needs a different altitude and a different hour of the day.
  - **Not on the Monday tram.** Weeks 7 and 28 were reviewed in my head between Fennick and Greywater Docks, and both reviews concluded that things were roughly fine. They were two of the three worst weeks of the year.
  - **Not as a verdict on the week.** Step 3 asks for a pattern. A score is a different thing, and the weekly note already has one.
Source: []
syl-icon: 🔂
Dashboard_Prefix: FRAMEWORK
created: 2025-01-05
updated: 2025-12-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
