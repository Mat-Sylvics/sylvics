---
ContentType: Subscription
tags:
  - subscription
Cost: 49
Billing_Cycle: Monthly
Subscription_Category: Health
Renewal_Date: 2026-01-05
Subscription_Status: Active
cssclasses:
  - dashboard
  - cards
  - sylvics-fullscreen
sylvics-up: "[[2. Bills & Subscriptions]]"
Dashboard_Layout:
  - color: "#fbbf24"
    icon: 💳
    label: PAYMENTS
    key: ""
    type: subscription_tracker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#fbbf24"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 66%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#fbbf24"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 33%
    hideZero: false
    allowCreate: true
Header_Schema:
  - color: "#fbbf24"
    icon: 🚦
    label: Status
    key: Subscription_Status
    type: select
    options:
      - Active
      - Paused
      - Canceled
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Category
    key: Subscription_Category
    type: select
    options:
      - Entertainment
      - Software
      - Utilities
      - Education
      - Health
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 💰
    label: Cost
    key: Cost
    type: currency
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🔁
    label: Billing Cycle
    key: Billing_Cycle
    type: select
    options:
      - Daily
      - Weekly
      - Monthly
      - Quarterly
      - Yearly
    formula: ""
    folder: ""
    hideZero: false
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Compact
Inherit_Blueprint: ""
Dashboard_Header_Color: "#fbbf24"
Strip_Emojis: true
Cover_Alignment: Right
Dashboard_Background: ""
Dashboard_Prefix: SUBSCRIPTION
Dashboard_Prefix_Color: "#fde68a"
syl-icon: 🏋️
Notes: |-
  **49 euros a month** for [[🏋️ Foundry Barbell]], taken from `Harbour Mutual current` on the 5th.

  Six platforms, no mirrors, open at 06:30, which is the only hour I reliably have. It is where all of [[📂 Three strength blocks]] happened this year, including the block written around a finger.

  - The membership pays for the room and the bars. The programme is a separate line: [[Bram Keller]] is paid through [[💳 Strength coaching]].
  - Category `Health & Fitness`, and the one line the [[🔹 Sunday money check]] has never made me defend.

  Keep.
created: 2025-01-05
updated: 2025-09-07
demo: true
Ledger_Match:
  - "Barbell gym"
  - "Foundry Barbell"
---

```sylvics-view
EntityDashboardHero
```
