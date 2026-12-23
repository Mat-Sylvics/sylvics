---
ContentType: Subscription
tags:
  - subscription
Cost: 15
Billing_Cycle: Monthly
Subscription_Category: Software
Renewal_Date: 2026-01-15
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
syl-icon: 📮
Notes: |-
  **Keep.** Decided properly on 14 June, the same afternoon the office lamp went up: the newsletter stays on [[🏢 Quillstack]] and I stop reading comparison pages about other platforms.

  - **15 euros a month**, on the 15th, from `Harbour Mutual current`. Category `Subscriptions`.
  - It sends *Slack in the System* on Thursdays at 07:30 and has never once sent it at 07:31. Everything it carries is in [[📂 Slack in the System - 2025 issues]].
  - Two sponsored slots pay for a year of it.

  **The price step.** The plan goes to **29 euros at 2,500 subscribers**. I ended December at 2,460. I note this with interest and without alarm: forty more readers is a bill I would be glad to get.

  > [!note] At the money check
  > The [[🔹 Sunday money check]] asks one question of every line here: did I use it this month. This one answers itself twice a month.
created: 2025-01-05
updated: 2025-12-21
demo: true
Ledger_Match:
  - "Newsletter platform"
  - "Quillstack"
---

```sylvics-view
EntityDashboardHero
```
