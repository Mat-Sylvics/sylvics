---
ContentType: Subscription
tags:
  - subscription
Cost: 60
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
syl-icon: 📋
Notes: |-
  **Keep.** 60 euros a month to [[Bram Keller]] for the programme and one review a month, on top of the gym itself.

  What it bought in 2025 is [[📂 Three strength blocks]]: a block rewritten around a finger in April, a test he refused to let me take in June, and three lifts in November that all went.

  I could write my own programme. I would also rewrite it every fortnight. The 60 euros is for the pencil, and for somebody else holding it.
created: 2025-01-05
updated: 2025-11-23
demo: true
Ledger_Match:
  - "Strength coaching"
  - "coaching with Bram"
  - "Bram, monthly coaching"
---

```sylvics-view
EntityDashboardHero
```
