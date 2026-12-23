---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - culture
  - science
  - history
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
Source Link: https://psychclassics.yorku.ca/Ebbinghaus/index.htm
Fact_Details: |-
  [[🏛️ Hermann Ebbinghaus]] ran the experiments behind the forgetting curve on **one person: himself**. For [[🔬 Memory - A Contribution to Experimental Psychology]] (1885) he learned lists of nonsense syllables, each a consonant, a vowel and a consonant, and timed how much faster he could relearn them later.

  A sample of one, with no control group. The curve has been reproduced since, which is why it is still taught.

  **Why I kept it:** it makes me less shy about my own small experiments, and more careful about what I claim from them. Notes in [[📖 Ebbinghaus on forgetting]].
Source:
  - "[[🔬 Memory - A Contribution to Experimental Psychology]]"
  - "[[📖 Ebbinghaus on forgetting]]"
syl-icon: 🧠
Dashboard_Prefix: FACT
created: 2025-04-26
updated: 2025-04-26
demo: true
---

```sylvics-view
EntityDashboardHero
```
