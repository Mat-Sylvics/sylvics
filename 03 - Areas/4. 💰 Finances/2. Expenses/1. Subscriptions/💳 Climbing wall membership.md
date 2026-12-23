---
ContentType: Subscription
tags:
  - subscription
Cost: 42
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
syl-icon: 🧗
Notes: |-
  Monthly membership at [[🏋️ Chalkline Climbing]], **42 euros**, taken on the 5th with the gym and the coaching. Saturdays at 11:00 since 2022; the habit it pays for is [[🪁 Bouldering]].

  **Paused April to June at half price.** After the finger in March, Nico Albrecht offered the injury rate without my asking: 21 euros a month for three months, on the understanding that I would keep coming and stay on slabs. I did both.

  - April, May, June: 21
  - Back to 42 from July

  I thought about cancelling for those three months and am glad I did not. Half price kept me walking through the door, and walking through the door is most of what a membership buys.

  ### Pause log

  - **5 July 2025**: First full charge again, 42.
  - **5 June 2025**: Third and last month at 21.
  - **5 April 2025**: First month at the injury rate, 21. No crimping until further notice.
  - **15 March 2025**: The finger. Asked about pausing the following Saturday.
created: 2025-01-05
updated: 2025-07-06
demo: true
Ledger_Match:
  - "Climbing wall"
  - "Chalkline"
---

```sylvics-view
EntityDashboardHero
```
