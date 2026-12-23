---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - etymology
  - definition
  - engineering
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
Source Link: https://www.infoq.com/presentations/Simple-Made-Easy/
Definition_Details: |-
  Rich Hickey's distinction, from the talk [[🎬 Simple Made Easy]] (paraphrase, not quotation):

  - **Simple** is about the thing itself. One role, one concept, not braided together with others. It can be judged from outside.
  - **Easy** is about us. Near to hand, familiar, already installed. It depends on who is asking.

  The two come apart all the time. The easy option is often the tangled one, and untangling is hard work.

  **Origin:** *simple* is from Latin *simplex*, literally **one fold**: *sim-* (one, as in *semel*, once) and the root of *plicare*, to fold. Its opposite, *complex*, is braided together. *Easy* comes through Old French *aisié*, from *aise*, comfort or elbow room. Hickey takes it back to Latin *adjacens*, **lying near**. Dictionaries call that derivation likely but uncertain.

  **Why I watched it.** It is [[Priya Raman]]'s favourite talk, and I watched it to understand her objections. When she says a design is *not simple* she does not mean it is hard to build. She means two things have been folded into one and will have to be changed together for ever.

  I had been hearing *this is difficult* when she was saying *this is braided*. It saved us at least one argument.
Source:
  - "[[🎬 Simple Made Easy]]"
syl-icon: 🪢
Dashboard_Prefix: DEFINITION
created: 2025-02-08
updated: 2025-05-11
demo: true
---

```sylvics-view
EntityDashboardHero
```
