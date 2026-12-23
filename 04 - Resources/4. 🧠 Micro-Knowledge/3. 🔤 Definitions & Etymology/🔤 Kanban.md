---
Status: ⏳ Consuming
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
Source Link: https://en.wikipedia.org/wiki/Kanban
Definition_Details: |-
  The **card that authorises making or moving more**. In the system [[🏛️ Taiichi Ohno]] describes in [[📕 Toyota Production System]], a later process takes parts from an earlier one, and the card that travelled with those parts goes back as the order to replace them. No card, no production.

  The software sense, a board of columns with limits on work in progress, is a descendant. The limit is the point of it, and it is the part people leave out.

  **Origin:** Japanese 看板, *kanban*: **signboard**. *Kan* is to look at, *ban* is a board. The everyday word is a shop sign.

  The principle underneath is [[🧩 Pull systems]].
Source:
  - "[[📕 Toyota Production System]]"
syl-icon: 🪧
Dashboard_Prefix: DEFINITION
created: 2025-10-18
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
