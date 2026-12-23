---
Status: 📥 Inbox
ContentType: Micro-Knowledge
tags:
  - formula
  - math
  - probability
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
Type: Theorem
Favorite: true
Formula_Details: |-
  $$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)}$$

  - **P(H)**: the [[🔤 Prior]], what I believed about the hypothesis before the evidence
  - **P(E | H)**: the likelihood, how probable this evidence is if the hypothesis is true
  - **P(E)**: the evidence, how probable it is overall: P(E | H) P(H) + P(E | not H) P(not H)
  - **P(H | E)**: the posterior, what I should believe now

  **Posterior equals prior times likelihood, over evidence.** The denominator is only there to make the answers add up to one.

  **The taxi.** A cab is involved in a hit-and-run at night. 85 percent of the city's cabs are Green and 15 percent are Blue. A witness says the cab was Blue, and when tested under the same conditions the witness names the colour correctly 80 percent of the time.

  - Prior that it was Blue: 0.15
  - Witness says Blue and it was Blue: 0.15 × 0.80 = **0.12**
  - Witness says Blue and it was Green: 0.85 × 0.20 = **0.17**
  - Posterior: 0.12 / (0.12 + 0.17) = 0.12 / 0.29 ≈ **0.41**

  So after a fairly reliable witness says Blue, Green is still the better bet. Everyone in the room said 80 percent, me included, which is what ignoring the base rate sounds like.

  **Odds form**, which I find easier on a tram: prior odds 15 to 85, likelihood ratio 0.80 / 0.20 = 4, posterior odds 60 to 85, and 60 / 145 ≈ 0.41 again.

  It landed twice: once on the whiteboard in [[🎓 Lecture 14 - Updating beliefs with Bayes]], and once as a picture, the square cut into strips, in [[🎬 Bayes theorem, the geometry of changing beliefs]]. Then I typed it out as [[Bayes update on a grid]] and watched the posterior move.

  Last checked by hand on 28 October, both ways round, and both gave 0.41.
Source:
  - "[[🎓 Lecture 14 - Updating beliefs with Bayes]]"
  - "[[🎬 Bayes theorem, the geometry of changing beliefs]]"
syl-icon: 🚕
Dashboard_Prefix: FORMULA
created: 2025-10-21
updated: 2025-10-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
