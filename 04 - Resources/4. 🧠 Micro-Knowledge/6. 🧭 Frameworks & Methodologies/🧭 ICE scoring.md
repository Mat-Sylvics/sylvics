---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - framework
  - productivity
  - strategy
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🧭 0. Frameworks Masterpage]]"
Dashboard_Theme: Framework
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Frameworks.png
Header_Schema:
- color: '#14b8a6'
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
  - framework
  - productivity
  - systems
  - mental_model
  - strategy
  - decisions
  - discovery
  - editing
  - newsletter
  - operations
  - product
  - quality
  - risk
  - statistics
  - writing
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - framework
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
- color: '#14b8a6'
  icon: 🧭
  label: HOW IT WORKS
  key: Framework_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#14b8a6'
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
- color: '#14b8a6'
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
Favorite: false
Framework_Details: |-
  Three numbers for ranking things that compete for the same time. It comes from growth teams, where it is usually credited to Sean Ellis. Every project note in this vault carries the three.

  1. **Impact.** If this works, how much does it matter? 1 to 10.
  2. **Confidence.** How sure am I that it will work, on evidence and not on hope? 1 to 10.
  3. **Ease.** How little will it cost in time and trouble? 10 is an afternoon.
  4. **Score.** The project notes show the average of the three.

  **Two of mine, as scored on the day**

  | Project | I | C | E | Score |
  |---|---:|---:|---:|---:|
  | [[📂 Home office in the spare room]] | 5 | 8 | 6 | 6.3 |
  | [[📂 Carrier Scorecards discovery]] | 8 | 5 | 4 | 5.7 |

  The spare room outscored the most interesting work of the autumn. That is the method working as designed, and a reason not to obey it.

  **Use when:** there are more than five candidates and I am about to pick the one I like.

  **Not for:**

  - Comparing a room with a product. The scale is only honest inside one list.
  - Anything where **Confidence** is a guess about a guess. In November ICE put the ranked list first among the scorecard prototypes. The sessions showed it is the part people trust least.

  > [!note]
  > The useful number is Confidence, because it is the one I have to defend. A 5 means go and find out, and discovery is how a 5 becomes a 7 or a 2.
Source: []
syl-icon: 🧊
Dashboard_Prefix: FRAMEWORK
created: 2025-01-06
updated: 2025-11-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
