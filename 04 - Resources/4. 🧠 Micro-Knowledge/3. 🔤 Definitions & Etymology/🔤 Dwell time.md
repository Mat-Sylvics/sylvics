---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - etymology
  - definition
  - logistics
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
Source Link: https://www.etymonline.com/word/dwell
Definition_Details: |-
  How long freight **sits still** at one point in its trip: a container in the terminal stack, a lorry at a gate, a pallet on a dock. Clock starts on arrival, stops on departure.

  Heard a dozen times on the harbour tour at dusk, second day of the [[✈️ Rotterdam customer visit]]. Nobody defined it. Everybody had a number for it.

  **Origin:** Old English *dwellan* meant to lead astray, hinder or delay. *To linger* came next, and *to live somewhere* only after that. So freight that dwells is using the word in its older sense.

  **An example from my work, added in September.** Dwell is one of the measures on the table in [[📂 Carrier Scorecards discovery]], and the awkward one. A carrier's collection can be late because the carrier was slow or because the terminal sat on the box.

  A score that blames a carrier for someone else's dwell is not a fair score. Whose clock it is has to be settled before the number goes anywhere near a ranking.
Source: []
syl-icon: ⏲️
Dashboard_Prefix: DEFINITION
created: 2025-02-05
updated: 2025-09-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
