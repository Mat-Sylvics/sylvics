---
tags:
  - bill
Provider: Mutual insurer
Cost: 96
Billing_Cycle: Yearly
Renewal_Date: 2026-03-10
Bill_Status: Active
Bill_Category: Insurance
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
syl-icon: 🛋️
Notes: |-
  **96 euros a year, due in March.** One household contents policy with a mutual insurer, for everything inside the [[🏡 Flat on Lindgate Street]] that is ours and not Henrik's.

  I renewed it in March without reading it, which is how these things are meant to go. Then the old laptop died on 6 October, and on the 7th I read all of it.

  - The [[📦 Laptop]] is on the schedule now, with the receipt and the serial number.
  - A machine that dies of old age is not a claim. I knew that. I checked anyway.
  - What each policy covers, and what to photograph before claiming, is in [[Insurance policies at a glance]].

  ### Schedule checks

  - **Done:** Add the new laptop with its receipt
  - **Done:** Take the dead laptop off the schedule
  - **Open:** Photograph the office now that it has things in it
  - **Open:** Ask whether the bikes in the hallway count as contents
created: 2025-01-11
updated: 2025-10-07
demo: true
---

```sylvics-view
EntityDashboardHero
```
