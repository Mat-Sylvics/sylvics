---
Status: 📥 Inbox
ContentType: Micro-Knowledge
Type:
tags:
  - etymology
  - definition
  - statistics
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🔤 0. Etymology Masterpage]]"
Dashboard_Theme: Definition
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Etymology.png
Header_Schema:
  - color: "#eab308"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ Consuming
      - 🗂️ Library
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
    hideValues:
      - etymology
      - definition
  - color: "#e5e7eb"
    icon: 🌐
    label: Source Link
    key: Source Link
    type: url
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ❤️
    label: Favorite
    key: Favorite
    type: favorite
    options: []
    formula: ""
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#eab308"
    icon: 🔤
    label: DEFINITION AND ORIGIN
    key: Definition_Details
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#eab308"
    icon: 📚
    label: SOURCE
    key: Source
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    notInText: true
Favorite: false
Source Link: https://en.wikipedia.org/wiki/Prior_probability
Definition_Details: |-
  What I believed, and how strongly, **before the new data arrived**. In Bayesian terms, the probability given to a hypothesis ahead of the evidence. The data turn it into a posterior, which is the prior for next time.

  From [[🎓 Lecture 14 - Updating beliefs with Bayes]], my first session back after Hamburg and the cold. The arithmetic is in [[📐 Bayes' rule]]. The picture that made it stay is in [[🎬 Bayes theorem, the geometry of changing beliefs]].

  **Origin:** Latin *prior*, former or earlier, the comparative form that also gives us *a priori*.

  **Note to self:** a prior is not a prejudice. It is a prejudice that has agreed to be updated.
Source:
  - "[[🎓 Lecture 14 - Updating beliefs with Bayes]]"
  - "[[🎬 Bayes theorem, the geometry of changing beliefs]]"
syl-icon: 🔮
Dashboard_Prefix: DEFINITION
created: 2025-10-21
updated: 2025-10-26
demo: true
---

```sylvics-view
EntityDashboardHero
```
