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
Favorite: true
Source Link: https://www.etymonline.com/word/exception
Definition_Details: |-
  A shipment event that **departs from the plan**: late, damaged, held, mis-routed, short, refused. Everything that goes as booked is silent. An exception is the part of the day that needs a person.

  Halden Flow recognises 23 types; the table is in [[Halden Flow exception codes]].

  **Origin:** Latin *exceptio*, from *excipere*, **to take out**: *ex* (out) and *capere* (to take). The thing taken out of the rule.

  The working belief behind the product is [[💎 An exception is information about the process and not a nuisance in it]].

  **An example from my work.** In [[📂 Exceptions Inbox general availability]] the word had to mean one thing to engineers, dispatchers and Sales. It did not.

  - To a **dispatcher** it is a phone call they are about to have to make.
  - To an **engineer** it is an event with a code.
  - To a **customer** it is *where is my container*.

  I wrote this definition on 8 January so that the spec and the reference table would at least agree with each other.
Source: []
syl-icon: 🚨
Dashboard_Prefix: DEFINITION
created: 2025-01-08
updated: 2025-03-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
