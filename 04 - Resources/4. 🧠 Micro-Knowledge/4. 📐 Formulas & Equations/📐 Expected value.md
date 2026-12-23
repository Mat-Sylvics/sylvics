---
Status: 🗂️ Library
ContentType: Micro-Knowledge
tags:
  - formula
  - math
  - probability
  - decisions
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[📐 0. Formulas Masterpage]]"
Dashboard_Theme: Formula
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Micro-Knowledge - Formulas.png
Header_Schema:
- color: '#0ea5e9'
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
  - formula
  - physics
  - math
  - chemistry
  - decisions
  - memory
  - money
  - probability
  - queues
  - statistics
  - systems
  - training
  - work
  formula: ''
  folder: ''
  hideZero: false
  hideValues:
  - formula
  - math
- color: '#e5e7eb'
  icon: 🏷️
  label: Category
  key: Type
  type: select
  options:
  - Equation
  - Theorem
  - Identity
  - Law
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
- color: '#0ea5e9'
  icon: 📐
  label: FORMULA
  key: Formula_Details
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#0ea5e9'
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
- color: '#0ea5e9'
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
Type: Equation
Favorite: false
Formula_Details: |-
  $$E[X] = \sum_{i} p_i\,x_i$$

  - **xᵢ**: each possible outcome, as a number
  - **pᵢ**: the probability of that outcome; the pᵢ must add up to 1
  - **E[X]**: the probability-weighted average of the outcomes

  It is what I would get **on average if I could make the same bet many times**. For a single bet it may be a value that can never actually occur: the expected value of one die is 3.5.

  It came in at the end of [[🎓 Lecture 4 - Conditional probability]], on the back of the probability trees: multiply along the branches, add at the leaves of the tree.

  **What it leaves out**

  - **The spread.** Two options with the same expected value can differ wildly in how bad the bad case is.
  - **Whether I get to repeat it.** An average over a thousand tries is cold comfort for a decision made once.
  - **How the outcomes feel.** Losses weigh more than gains of the same size, which the formula politely ignores.

  So in a [[🧭 One-page decision memo]] it goes under *options* as one line per option, with the worst case written next to it. It is an input to the recommendation, never the recommendation.

  **Worked example**

  **The exercise I used in the pricing workshop**, with round invented numbers so nobody argues about the data. A small studio can quote a job two ways:

  | Quote | Chance the client says yes | Expected value |
  |---|---|---|
  | 6,000 | 0.50 | 0.50 × 6,000 = **3,000** |
  | 4,500 | 0.80 | 0.80 × 4,500 = **3,600** |

  On expected value the lower quote wins by 600. Then the room found what the sum had not been told:

  1. At 4,500 the studio is busy 80 percent of the time and has no slack for the better job that arrives in week three.
  2. The probabilities were guesses. Move the first one from 0.50 to 0.60 and the two options tie at 3,600.
  3. The lower price becomes the reference point for the next quote.

  The useful output was not 3,600. It was the question *how sure are we about that 0.50*, which took the rest of the hour.
Source:
  - "[[🎓 Lecture 4 - Conditional probability]]"
syl-icon: 🎲
Dashboard_Prefix: FORMULA
created: 2025-02-25
updated: 2025-04-13
demo: true
---

```sylvics-view
EntityDashboardHero
```
