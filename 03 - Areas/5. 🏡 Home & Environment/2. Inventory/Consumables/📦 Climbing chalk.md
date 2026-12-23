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
Price: 3.5
Unit: blocks
Status: In Stock
Reorder_Link: ""
Consumable_Data: One 56 g **block**, to crush by hand.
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
syl-icon: 🧗
Notes: |-
  **One block, 3.50.** Counted in blocks, because that is how it is sold; I crush it into the [[🎒 Chalk bag]] by hand, over the sink.

  A block lasts about two months of Saturdays at [[🪁 Bouldering]]. It lasted much longer in the spring, when I was not allowed to pull on anything.

  Target is one. I buy the next when the bag is down to dust.
created: 2025-02-08
updated: 2025-12-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
