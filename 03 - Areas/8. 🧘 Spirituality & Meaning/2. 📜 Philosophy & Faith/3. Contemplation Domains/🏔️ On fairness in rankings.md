---
syl-icon: ⚖️
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
sylvics-fullscreen: true
sylvics-up: "[[1. The Existential Framework]]"
tags:
  - philosophy
  - contemplation
Status: Active
Priority: High
Synthesis: |-
  Two things arrived in the same month and would not stay apart.

  On 22 October Gideon Asante said, on a call I had expected to be easy, that any score will be gamed and that **small carriers will be punished by noise** ([[📞 Gideon's objection]]). Then on Sunday we started Sandel's lectures on the sofa (*Justice*), and the first hour is a man asking a room of students what they owe to the one person on the other track.

  Where I stand, for now:

  - A carrier with nine deliveries in a month and one late has an on-time rate of 89 percent. A carrier with 900 and 99 late has the same rate. Ranking them side by side is *accurate* and it is not fair.
  - The statistical half I can do something about: intervals instead of points, a minimum volume before a rank is shown at all, and patience, because [[💎 Extreme results drift back toward the average on their own]]. That is on the table in [[📂 Carrier Scorecards discovery]].
  - The other half is not statistics. A score takes a thing the small carrier cannot control, its size, and turns it into a reputation. I do not have a formula for what we owe them for that.

  > [!note] What Jonas said
  > That a building regulation is also a ranking, and nobody thinks a fire door is unfair to the small firm. I have not answered this yet.

  **Open:** whether fairness here means treating every carrier the same, or treating the uncertainty about each one honestly. I think the second. I am not sure a customer will pay for it.

  The objection came from [[🏢 Harbourline Freight]], and the method I am leaning on is practised in [[♦️ Statistics for decisions]].
Subtitle: What a score owes to the carrier with nine deliveries
Banner: ""
Subtitle_Key: Subtitle
Header_Schema:
  - color: "#F5C842"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Paused
      - Resolved
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🔺
    label: Priority
    key: Priority
    type: select
    options:
      - High
      - Medium
      - Low
    formula: ""
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#F5C842"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#F5C842"
    icon: 🧵
    label: SYNTHESIS
    key: Synthesis
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    noStretch: true
  - color: "#F5C842"
    icon: 🗂️
    label: HOW IT GREW
    key: ""
    type: forged_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    members: true
  - color: "#F5C842"
    icon: ➡️
    label: TURN INTO
    key: ""
    type: domain_evolution_forge
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#F5C842"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#F5C842"
    icon: 🧷
    label: MENTIONED HERE
    key: ""
    type: mentioned_here
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: "#F5C842"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    byName: true
    hideEmpty: true
  - color: "#F5C842"
    icon: 🌱
    label: USED IN
    key: ""
    type: domain_vault_application
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    hideEmpty: true
    fill: true
  - color: "#F5C842"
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
    fill: true
    hideEmpty: true
  - color: "#F5C842"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#F5C842"
Strip_Emojis: true
Inherit_Blueprint: ""
Source:
  - "[[⚓ Sort what is mine from what is not]]"
  - "[[⚓ Say the plain thing]]"
Dashboard_Prefix: CONTEMPLATION DOMAIN
Dashboard_Prefix_Color: "#fde68a"
created: 2025-11-23
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
