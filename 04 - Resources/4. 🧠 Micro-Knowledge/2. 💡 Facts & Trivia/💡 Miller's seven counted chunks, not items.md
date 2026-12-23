---
Status: ⏳ Consuming
ContentType: Micro-Knowledge
Type:
tags:
  - culture
  - science
  - memory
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
Source Link: https://doi.org/10.1037/h0043158
Fact_Details: |-
  George A. Miller's 1956 paper, [[🔬 The Magical Number Seven, Plus or Minus Two]], is cited for the claim that people can hold seven things in mind. What he counted was **chunks**: units of meaning. A phone number can be ten digits or three groups.

  He was also half joking about the number. The paper opens with a complaint about being followed around by an integer (my paraphrase), and it ends doubting that the various sevens have one cause. Later work puts the figure nearer four.

  **Why I kept it:** the limit is real and the seven is not sacred. See [[📖 Miller on the limits of working memory]].

  **So what?** For the exception list this means: do not argue about seven rows against nine. **Group them.** Five groups a dispatcher can name beat forty rows a dispatcher can scroll. The concept note is [[🧩 Working memory limits]].
Source:
  - "[[🔬 The Magical Number Seven, Plus or Minus Two]]"
  - "[[📖 Miller on the limits of working memory]]"
syl-icon: 🔢
Dashboard_Prefix: FACT
created: 2025-08-03
updated: 2025-08-03
demo: true
---

```sylvics-view
EntityDashboardHero
```
