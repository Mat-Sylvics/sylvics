---
ContentType: Subscription
tags:
  - subscription
Cost: 390
Billing_Cycle: Yearly
Subscription_Category: Education
Renewal_Date: 2026-06-12
Subscription_Status: Paused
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
syl-icon: 🎓
Notes: |-
  Not a subscription. **390 euros per module**, twice in 2025, kept here so that the money check sees a cost that would otherwise ambush me twice a year.

  | Module | Paid | Amount |
  |---|---|---|
  | Statistics for Product Decisions I | 14 January | 390 |
  | Statistics for Product Decisions II | 12 June | 390 |

  Both to [[🏢 Vellan Open College]], both from `Harbour Mutual current`, both `Education`. The June receipt is filed as [[Receipt - Course fees - Jun 2025]]. The course itself is [[📂 Statistics for Product Decisions]].

  **780 euros for the year**, for 81 in the second module and a way of reading a number that I did not have in January. Per Tuesday evening it comes to about 24 euros, which is less than a takeaway in the bad week of February.

  **Status: paused.** The last exam was on 9 December and I have not enrolled in anything for 2026. The card shows 390 because that is what one module costs. If I book another, it will be a decision, not a renewal.
created: 2025-01-12
updated: 2025-12-14
demo: true
Ledger_Match:
  - "Course fee"
---

```sylvics-view
EntityDashboardHero
```
