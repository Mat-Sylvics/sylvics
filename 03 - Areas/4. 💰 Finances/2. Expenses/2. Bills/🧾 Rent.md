---
tags:
  - bill
Provider: Henrik Solvang
Cost: 720
Billing_Cycle: Monthly
Renewal_Date: 2026-01-01
Bill_Status: Active
Bill_Category: Housing
cssclasses:
  - dashboard
  - cards
  - sylvics-fullscreen
sylvics-up: "[[2. Bills & Subscriptions]]"
Dashboard_Layout:
  - color: "#fbbf24"
    icon: 🧾
    label: PAYMENTS
    key: ""
    type: bill_tracker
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
    key: Bill_Status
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
    key: Bill_Category
    type: select
    options:
      - Utilities
      - Housing
      - Insurance
      - Taxes
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏢
    label: Provider
    key: Provider
    type: text
    options: []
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
Dashboard_Prefix: BILL
Dashboard_Prefix_Color: "#fde68a"
syl-icon: 🔑
Notes: |-
  **720 euros on the 1st.** That is my half. The whole rent for the [[🏡 Flat on Lindgate Street]] is 1,440, and Jonas pays the other 720.

  - Standing order from `Harbour Mutual current` into the joint account, which pays [[Henrik Solvang]], the landlord. The rules for that account are in [[How we split the bills]].
  - It has gone out on the 1st twelve times this year and I have thought about it perhaps twice.
  - No increase in 2025. Henrik is fair, slow and careful with money, and all three work in my favour here.

  It is the first line of every month in the [[🔹 Sunday money check]], and the one line I never have to categorise.
created: 2024-12-30
updated: 2025-12-01
demo: true
Ledger_Match:
  - "Rent, my share"
---

```sylvics-view
EntityDashboardHero
```
