---
tags:
  - consumable
  - home/inventory
sylvics-up: "[[2. Consumables Hub]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Inventory_Count: 3
Target_Quantity: 2
Price: 2.2
Unit: bags
Status: In Stock
Reorder_Link: ""
Consumable_Data: 4 litre fleece bags with the **round collar**, packs of five.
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
syl-icon: 🧹
Notes: |-
  **Three left from a pack of five**, the only kind the [[📦 Vacuum cleaner]] takes.

  - One lasts about ten weeks of [[🔄 Saturday clean]], so a pack is most of a year.
  - The price here is per bag: 2.20, or 11 euros the pack.
  - Target is two. At two I buy the next pack, because the shop that stocks this size does not always stock this size.

  Kept in the hall cupboard, on top of the vacuum, so that changing a bag does not become a search.
created: 2025-02-01
updated: 2025-11-15
demo: true
---

```sylvics-view
EntityDashboardHero
```
