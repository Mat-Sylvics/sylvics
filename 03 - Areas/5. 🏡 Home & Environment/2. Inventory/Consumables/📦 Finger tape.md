---
tags:
  - consumable
  - home/inventory
sylvics-up: "[[2. Consumables Hub]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Inventory_Count: 2
Target_Quantity: 2
Price: 3.2
Unit: rolls
Status: In Stock
Reorder_Link: ""
Consumable_Data: Zinc oxide tape, **1.25 cm x 10 m** rolls.
Dashboard_Layout:
  - color: "#fdba74"
    icon: 📦
    label: STOCK
    key: ""
    type: Consumable Tracker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 🛒
    label: WHAT TO BUY
    key: Consumable_Data
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 🔄
    label: USED FOR
    key: ""
    type: link_table
    folder: ""
    options:
      - skip=07 - Journal
      - skip=99 - Meta
      - skip=Masterpage
      - skip=Consumables Hub
      - skip=Consumables Restock List
      - skip=Shopping
      - direction=both
      - column=Note:file
      - column=In:folder
      - column=Next due:Next_Due
      - sort=folder
      - limit=15
      - empty=No note names this supply yet: link it from a chore, a protocol or an item.
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Header_Schema: []
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#fdba74"
To_Buy: false
Dashboard_Prefix: CONSUMABLE
Dashboard_Prefix_Color: "#fed7aa"
syl-icon: 🩹
Notes: |-
  **Eleven rolls this year.** In 2024 it was one, bought for [[🩹 2024-01-20 - Split fingertip]], and I lost it.

  The count follows the [[🦾 Finger pulley return protocol]] almost exactly: nothing before 15 March, then a roll every three weeks while the left ring finger was taped for every session, then slower from September.

  - One roll in the gym bag, one in the [[🎒 Chalk bag|chalk bag]] pocket.
  - I still tape for anything small and crimpy at [[🪁 Bouldering]]. Ilse says this is habit now, not treatment, and that she has no objection to habits.
created: 2025-03-22
updated: 2025-12-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
