---
ContentType: Subscription
tags:
  - subscription
Cost: 9
Billing_Cycle: Monthly
Subscription_Category: Entertainment
Renewal_Date: 2025-04-18
Subscription_Status: Canceled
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
syl-icon: 🎬
Notes: |-
  **Cancelled on 6 April 2025.**

  Nine euros a month, on the 18th. We took it out to watch [[🍿 Severance]] weekly through the launch, finished that, and then did not open it again.

  The [[🔹 Sunday money check]] on 6 April asked its one question, *did I use this*, and the honest answer was **not since the last episode**: January, February and March charged, one series watched, nothing opened since 21 March. Cancelled before the kettle boiled. It is in the daily note, [[2025-04-06-Sunday]], between Emil's leeks and Housel.

  - Last charge: 18 March
  - Saved since: 9 euros a month, 81 by the end of the year
  - `Subscriptions` in the budget went from 75 to 66

  If something comes along that we want to watch every week, one month costs nine euros and can be cancelled the same evening. That is a rental, and a rental is fine.
created: 2025-01-05
updated: 2025-04-06
demo: true
Ledger_Match:
  - "Film streaming"
---

```sylvics-view
EntityDashboardHero
```
