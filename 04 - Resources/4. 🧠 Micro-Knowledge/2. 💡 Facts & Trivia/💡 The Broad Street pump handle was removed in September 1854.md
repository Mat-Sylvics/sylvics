---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - culture
  - history
  - science
  - medicine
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
Source Link: https://en.wikipedia.org/wiki/1854_Broad_Street_cholera_outbreak
Fact_Details: |-
  During the cholera outbreak in Soho, London, [[🏛️ John Snow]] persuaded the parish Board of Guardians that the Broad Street pump was the source. The handle was taken off on **8 September 1854**.

  The part the legend leaves out: the outbreak was **already declining**. Many residents had fled, and Snow says so himself in [[🔬 On the Mode of Communication of Cholera]]. He does not claim that removing the handle ended the epidemic. He says it is impossible to know whether the well still held the poison by then.

  **Why I kept it:** written at Mum's kitchen table in Averley. The hero of the story is more careful than the story. My notes: [[📖 Snow on the Broad Street pump]].

  **The same check on my own charts:** before I credit a release with a drop in open exceptions, I look at **what the line was doing the week before**. If it was already falling, I have a pump handle and not a result.
Source:
  - "[[🔬 On the Mode of Communication of Cholera]]"
  - "[[📖 Snow on the Broad Street pump]]"
syl-icon: 🚰
Dashboard_Prefix: FACT
created: 2025-06-07
updated: 2025-06-08
demo: true
---

```sylvics-view
EntityDashboardHero
```
