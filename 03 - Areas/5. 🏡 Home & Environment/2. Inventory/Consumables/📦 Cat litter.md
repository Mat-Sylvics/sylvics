---
tags:
  - consumable
  - home/inventory
sylvics-up: "[[2. Consumables Hub]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Inventory_Count: 1
Target_Quantity: 1
Price: 13.9
Unit: bags
Status: In Stock
Reorder_Link: Whisker & Co, Fennick Row
Consumable_Data: 10 litre bag, **wood pellet, unscented**.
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
syl-icon: 🪣
Notes: |-
  **One bag a month.** 13.90 at [[🛒 Whisker & Co]] on Fennick Row, usually on the first Saturday.

  - It goes into the tray on alternate days and gets a full change once a month: [[🔄 Litter tray]].
  - Target is one bag, because there is nowhere in the [[🏡 Flat on Lindgate Street]] to keep two.
  - Unscented, because Pallet has opinions.
created: 2025-01-12
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero
```
