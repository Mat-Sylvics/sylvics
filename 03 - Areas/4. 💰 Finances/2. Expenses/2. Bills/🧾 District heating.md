---
tags:
  - bill
Provider: Northlight Energy
Cost: 45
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
syl-icon: ♨️
Notes: |-
  My share is **about 45 euros a month**, taken on the 2nd with the electricity. The instalment is the same in July as in January; the use is not, and the yearly statement from [[🏢 Northlight Energy]] is where winter shows up.

  The [[🏡 Flat on Lindgate Street]] is on the third floor with a north-east window in the spare room, so most of what we burn goes out through one frame.

  > [!note] December
  > The [[🔄 Boiler valve]] stuck on the 4th and the bathroom was cold until the 15th. That was the building's fault and the landlord's to fix. The bill did not go down by a cent.

  ### Readings

  - **15 December 2025**: Not a reading. Bathroom radiator warm again after eleven days; the meter did not notice either way.
  - **1 October 2025**: 34.43 MWh. 0.18 for the whole summer, which is the towel rail.
  - **1 July 2025**: 34.25 MWh. 0.52 since April, nearly all of it before Easter.
  - **1 April 2025**: 33.73 MWh. 2.31 for January to March. This is the quarter the other three pay for.
  - **1 January 2025**: 31.42 MWh on the heat meter in the ground-floor cupboard.
created: 2025-01-02
updated: 2025-12-15
demo: true
Ledger_Match:
  - "District heating"
---

```sylvics-view
EntityDashboardHero
```
