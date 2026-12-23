---
tags:
  - bill
Provider: Municipal waterworks
Cost: 30
Billing_Cycle: Quarterly
Renewal_Date: 2026-01-08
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
syl-icon: 🚰
Notes: |-
  Quarterly, to the municipal waterworks, **about 30 euros my share**. The meter for the [[🏡 Flat on Lindgate Street]] is under the kitchen sink, behind the bucket.

  It comes four times a year, so it never looks like a habit, and the [[🔹 Sunday money check]] is where I notice it. Two showers a day on gym days is most of it.

  ### Readings

  - **8 October 2025**: Third quarter: 23 cubic metres, a week of them poured onto the balcony in July. My share 31.10.
  - **8 July 2025**: Second quarter: 21 cubic metres. My share 29.40.
  - **8 April 2025**: First quarter: 22 cubic metres. My share 30.20.
  - **8 January 2025**: Last quarter of 2024: 20 cubic metres. My share 28.60.
created: 2025-01-12
updated: 2025-10-12
demo: true
---

```sylvics-view
EntityDashboardHero
```
