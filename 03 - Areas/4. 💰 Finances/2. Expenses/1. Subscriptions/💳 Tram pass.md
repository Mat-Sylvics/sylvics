---
ContentType: Subscription
tags:
  - subscription
Cost: 48
Billing_Cycle: Monthly
Subscription_Category: Utilities
Renewal_Date: 2026-01-03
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
syl-icon: 🚋
Notes: |-
  Monthly pass from [[🏢 Vellan Transit]], **48 euros**, renews on the 3rd. Category `Transport` in the ledger, not `Subscriptions`, which the [[🔹 Sunday money check]] has to remember every month.

  - Line 4, Fennick to Greywater Docks, 24 minutes, three office days a week.
  - From 3 March the same line runs on to Marsh End, so Saturdays at the wall are on the pass too.
  - I cycle from April to October and keep the pass anyway. I have done the sum. Rain wins.
created: 2025-01-05
updated: 2025-03-09
demo: true
Ledger_Match:
  - "Tram pass"
---

```sylvics-view
EntityDashboardHero
```
