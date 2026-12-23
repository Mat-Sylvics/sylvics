---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - framework
  - statistics
  - mental_model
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
Favorite: true
Framework_Details: |-
  Asked in this order, out loud when a chart is carrying a decision.

  1. **What is the axis?** Where does it start, what are the units, is it a count or a rate. A truncated axis turns a ripple into a cliff.
  2. **What is missing?** The denominator, the spread, the months before the chart begins, the customers who left.
  3. **Compared with what?** Last year, the other group, doing nothing. A number with no neighbour is decoration.
  4. **Who made it?** And what did they want me to conclude. Not an accusation. Every chart has an author.
  5. **What would change it?** Which choice of scale, period or grouping would make the picture say the opposite.

  **Use when:** a slide is about to win a meeting, starting with my own the evening before.

  **Not for:** cross-examining a colleague's rough sketch in stand-up. A team that gets five questions for every chart stops showing charts.

  > [!note] Mine, not his
  > Huff ends [[📕 How to Lie with Statistics]] with five questions of his own. I kept his *who says so* and his *what is missing*, and dropped *does it make sense*, because it flatters the person asking. Written at my mother's kitchen table in Averley, the day after finishing the book.

  The claim underneath is [[💎 A chart is an argument and can be cross-examined]]. The opposite experience, a chart that answers all five before you can ask, is [[🎬 The best stats you've ever seen]].

  My reading notes on the book are in [[📖 Huff on charts that lie]].

  **Before my own slides go out**

  - Axis from zero, or the slide says why not. *Done as a habit.*
  - The interval is drawn, not mentioned. *Done.*
  - One colour for the point, grey for everything else, as in [[House style for charts]]. *Done.*
  - The comparison is on the same slide as the claim. *Done.*
  - One real Tuesday next to every average. **Still not a habit.**
Source:
  - "[[📕 How to Lie with Statistics]]"
  - "[[📖 Huff on charts that lie]]"
syl-icon: 📊
Dashboard_Prefix: FRAMEWORK
created: 2025-04-19
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero
```
