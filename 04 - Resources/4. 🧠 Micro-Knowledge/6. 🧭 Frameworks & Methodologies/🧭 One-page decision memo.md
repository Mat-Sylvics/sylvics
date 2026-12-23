---
Status: 🗂️ Library
ContentType: Micro-Knowledge
Type:
tags:
  - framework
  - strategy
  - writing
  - decisions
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
  From [[Leona Abara]], who would not read a second page. I have reconstructed it from memory three times since 2019 and wrote it down on 7 January so that there would not be a fourth.

  1. **Question.** One sentence that ends in a question mark and can be answered yes, no or with a date.
  2. **Options.** Two to four, each with its cost. *Do nothing* is always one of them.
  3. **Recommendation.** One option, in the first person, with the date it takes effect.
  4. **What would change my mind.** The evidence that would make me recommend something else. It has to be something that could actually turn up.

  **Use when:** a decision belongs to someone else and I owe them a recommendation. Or it belongs to me and I can feel myself circling.

  **Rules she never wrote down**

  - One page. If it runs over, the question is two questions.
  - The recommendation has to survive being read without the options.
  - No adjectives in the options. Costs, dates, names.

  > [!note] The fourth part is the whole trick
  > Parts 1 to 3 are a tidy opinion. Part 4 makes it a position somebody can argue with, and it tells the reader which fact to go and get.

  The hardest one I have written is [[📌 Write the memo recommending the slip]], on the night of 12 February. Turned on my own decisions, the same shape is [[Decision journal template]].

  **The page itself**

  ```text
  QUESTION        Do we ... by ... ?
  OPTIONS         A  ...            costs ...
                  B  ...            costs ...
                  C  do nothing     costs ...
  RECOMMENDATION  I recommend B, from <date>.
  WHAT WOULD      If <observable thing> happens before <date>,
  CHANGE MY MIND  I would recommend A.
  ```

  The red pen is in [[🕰️ Leona's red pen]]. The habit of writing down what would change my mind **before** the outcome is known I owe partly to the decision-making interviews on [[🎙️ The Knowledge Project]], which is where I first heard of people keeping a decision journal at all.
Source:
  - "[[Leona Abara]]"
syl-icon: 📄
Dashboard_Prefix: FRAMEWORK
created: 2025-01-07
updated: 2025-09-26
demo: true
---

```sylvics-view
EntityDashboardHero
```
