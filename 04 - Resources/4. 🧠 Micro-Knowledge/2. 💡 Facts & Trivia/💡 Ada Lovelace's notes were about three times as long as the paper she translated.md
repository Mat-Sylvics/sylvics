---
Status: ⏳ Consuming
ContentType: Micro-Knowledge
Type:
tags:
  - culture
  - history
  - science
  - computing
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[💡 0. Trivia Masterpage]]"
Dashboard_Theme: Trivia
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Trivia.png
Header_Schema:
- color: '#a855f7'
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
  - culture
  - history
  - science
  - geography
  - charts
  - computing
  - habit
  - logistics
  - medicine
  - memory
  - stoicism
  - systems
  - writing
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - culture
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
- color: '#a855f7'
  icon: 💡
  label: DETAILS
  key: Fact_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#a855f7'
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
- color: '#a855f7'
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
Source Link: https://www.fourmilab.ch/babbage/sketch.html
Fact_Details: |-
  In 1842 the Italian engineer Luigi Menabrea published, in French, an account of Charles Babbage's proposed Analytical Engine. [[🏛️ Ada Lovelace]] translated it into English for *Taylor's Scientific Memoirs* (1843) and added seven notes of her own, lettered **A to G** and signed only *A.A.L.*

  The notes run to roughly three times the length of the paper. Note G sets out, step by step, how the engine could compute Bernoulli numbers, which is why it is often called the first published computer program. The same note holds the caution I filed as [[💬 The Analytical Engine has no pretensions]].

  **Why I kept it:** the commentary outlived the thing it commented on.

  **So what?** A consoling fact for anyone who writes notes on other people's work. The translation was the assignment. **The notes were the contribution.**

  It is also the argument for a literature note having more of me in it than of the source.
Source: []
syl-icon: 📜
Dashboard_Prefix: FACT
created: 2025-10-12
updated: 2025-10-13
demo: true
---

```sylvics-view
EntityDashboardHero
```
