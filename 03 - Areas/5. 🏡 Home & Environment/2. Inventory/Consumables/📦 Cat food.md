---
tags:
  - consumable
  - home/inventory
sylvics-up: "[[2. Consumables Hub]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Inventory_Count: 9
Target_Quantity: 6
Price: 1.4
Unit: pouches
Status: In Stock
Reorder_Link: ""
Consumable_Data: |-
  85 g pouches, **the fish ones**.
  The dry food is a separate 2 kg bag.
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
syl-icon: 🐈
Notes: |-
  Pallet's. Two pouches a day and a handful of dry food she pretends not to want.

  Nine pouches in the cupboard, which is four and a half days. I restock at six, because the week I let it reach zero is recorded for ever in [[✏️ Jot - buy lamp bulb, cat food, stamps]].

  - Before any trip the count goes up to twenty and the shelf is labelled for Edith.
  - She came from the [[💸 Marsh End animal shelter]] in 2022 already certain about what she will and will not eat.
  - Lives in the bottom kitchen cupboard of the [[🏡 Flat on Lindgate Street]], behind a door she has learned to open.
created: 2025-01-12
updated: 2025-12-21
demo: true
---

```sylvics-view
EntityDashboardHero
```
