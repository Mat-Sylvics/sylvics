---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - concept
  - product
  - operations
  - own_term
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
Favorite: true
Concept_Details: |-
  **My own term, so handle with care.** I said it in the blameless retro on 19 March and wrote it down two days later so that I would stop redefining it mid-sentence.

  > [!note] Definition
  > The number of exceptions one dispatcher can **meaningfully handle** in one shift: read, understand, act on and close. Not see. Not dismiss.

  Three things follow if the idea holds.

  1. The budget is a property of **a person and a shift**, and it is small. It rests on [[🧩 Working memory limits]] and on the minutes in a morning.
  2. Anything shown beyond the budget is not handled later. It becomes background, and the screen teaches the dispatcher to ignore it.
  3. So a product that surfaces exceptions is **spending someone's budget** every time it adds a row. An exception type that cannot justify the spend should be grouped, delayed or handled by a rule.

  **What it is not:** a target, a service level or a cap on how many things may go wrong. Freight goes wrong at whatever rate it likes.

  It is the practical half of [[💎 An exception is information about the process and not a nuisance in it]]. Information nobody has the capacity to receive is not information yet.

  **Where I have seen it**

  **Rotterdam, February.** [[Rafael Quint]] said *show me Tuesday*, and Tuesday had 214 open exceptions per dispatcher before nine. Whatever the budget is, it is not 214.

  **Launch night, March.** In [[📂 Exceptions Inbox general availability]] the duplicates from auto-triage did their damage by this route. Each duplicate was harmless. Left on until morning, they would have spent every dispatcher's budget on nothing, which is why switching it off at 02:40 was right.

  **The digest.** [[🔍 Exceptions digest by e-mail]] is the idea in product form: five things at 07:00.

  **Open questions**

  - Nobody has measured it. My guess is tens per shift, not hundreds, and a guess is all it is. To ask [[Bao Nguyen]]: could closing times in the event stream give a first number?
  - Is it one budget, or one per kind of exception? A customs hold and a late scan are not the same weight.
  - Does it shrink through the shift? Parked with the other queue questions in [[🔭 Queueing theory for support and dispatch]].
Source: []
syl-icon: 🧮
Dashboard_Prefix: CONCEPT
created: 2025-03-21
updated: 2025-11-09
demo: true
---

```sylvics-view
EntityDashboardHero
```
