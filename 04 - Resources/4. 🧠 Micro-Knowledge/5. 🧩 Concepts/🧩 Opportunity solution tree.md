---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - product
  - mental_model
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🧩 0. Concepts Masterpage]]"
Dashboard_Theme: Concept
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Concepts.png
Header_Schema:
- color: '#10b981'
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
  - concept
  - psychology
  - philosophy
  - mental_model
  - science
  - design
  - economics
  - forecasting
  - health
  - learning
  - logistics
  - notes
  - operations
  - own_term
  - product
  - productivity
  - quality
  - sociology
  - statistics
  - systems
  - training
  - writing
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - concept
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
- color: '#10b981'
  icon: 🧩
  label: EXPLANATION
  key: Concept_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#10b981'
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
- color: '#10b981'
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
Concept_Details: |-
  A drawing that keeps four things apart which product teams habitually mix. It is Teresa Torres's, from [[📕 Continuous Discovery Habits]]. In my own words, top to bottom:

  1. **Outcome:** one measurable change the team is responsible for.
  2. **Opportunities:** customer needs, pains and wishes, in the customer's words, taken from interviews.
  3. **Solutions:** things we could build. Several under each opportunity, never one.
  4. **Assumption tests:** the cheapest way to find out whether a solution rests on something true.

  Its use is comparison. With one outcome and a spread of opportunities you choose **where** to work before arguing about **what** to build, and each solution has siblings to be compared with.

  **Example from work:** [[📌 Draw the opportunity tree for scorecards]], the first one I have drawn for real, on a whiteboard with [[Tomasz Wilk]]. The branches were easy. Writing the outcome so that a customer would recognise it took most of the time.

  **Often confused with:** a roadmap or a feature tree. If the second level reads *needs a dashboard*, it is a solution in a false moustache.

  Notes: [[📖 Torres on opportunity trees]]. Claim: [[💎 An opportunity is a customer problem and not a feature in disguise]].
Source:
  - "[[📕 Continuous Discovery Habits]]"
  - "[[📖 Torres on opportunity trees]]"
syl-icon: 🌳
Dashboard_Prefix: CONCEPT
created: 2025-09-14
updated: 2025-10-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
