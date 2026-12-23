---
tags:
  - bill
Provider: Northlight Energy
Cost: 38
Billing_Cycle: Monthly
Renewal_Date: 2026-01-02
Bill_Status: Active
Bill_Category: Utilities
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
syl-icon: 💡
Notes: |-
  **About 38 euros a month, my half.** [[🏢 Northlight Energy]] supplies the [[🏡 Flat on Lindgate Street]]; the amount moves a little with the seasons and I split it with Jonas like everything else the flat uses.

  - Same supplier as the [[🧾 District heating]], but a separate meter and a separate bill.
  - I read the meter on the first day of each quarter, in the stairwell cupboard. The four readings below are this year's.
  - The dark quarter costs about a quarter more than the summer one. Lamps and the oven, mostly.

  ### Readings

  - **1 October 2025**: 29,094 kWh. A quiet summer quarter, 560 units, of which the new desk motor can only be a few.
  - **1 July 2025**: 28,534 kWh. 590 units since April. The fridge does most of this on its own.
  - **1 April 2025**: 27,944 kWh. 720 units for the dark quarter: lamps on at four, the oven every Tuesday at 17:15.
  - **1 January 2025**: 27,224 kWh. Read on New Year's Day in the stairwell cupboard, by phone torch.
created: 2025-01-02
updated: 2025-10-01
demo: true
Ledger_Match:
  - "Electricity"
---

```sylvics-view
EntityDashboardHero
```
