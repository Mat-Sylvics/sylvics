---
tags:
  - bill
Provider: Pet insurer
Cost: 14
Billing_Cycle: Monthly
Renewal_Date: 2026-01-20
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
syl-icon: 🐈
Notes: |-
  **14 euros a month, on the 20th.** Accident and illness cover for Pallet, taken out the week she arrived at the [[🏡 Flat on Lindgate Street]].

  On 16 April the vet took out a tooth under anaesthetic and the bill was **380 euros**. The policy covered none of it. Dental work is excluded, in a paragraph I had not read in three years of paying.

  What I took from it:

  - Three years of premiums come to about 500 euros, and the one bill I have had was not covered.
  - That does not make the policy wrong. It covers the swallowed hair tie and the fall from the balcony, and I still want that.
  - It does mean the small bills are mine. April's transfer to the fund was 600 instead of 900, and that was the real cost.

  > [!note] Before anyone says yes
  > [[❓ A second cat]] would be a second policy and a second set of teeth. That belongs in the sum.

  ### Claims

  - **17 April 2025**: Dental surgery, 380 euros. Refused the next morning: teeth are excluded unless an accident broke them. No accident. She simply has teeth.
  - **20 January 2025**: Nothing claimed since the policy started in 2022.

  **Insured:** Pallet, grey, four.
created: 2025-01-20
updated: 2025-04-20
demo: true
Ledger_Match:
  - "Pet insurance"
---

```sylvics-view
EntityDashboardHero
```
