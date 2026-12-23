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
Price: 4.5
Unit: bulbs
Status: In Stock
Reorder_Link: ""
Consumable_Data: "LED, warm white, screw fitting: **one large cap, one small**."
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
syl-icon: 💡
Notes: |-
  **Two spares, one of each cap size, on the top shelf of the hall cupboard.**

  - The large cap is the one the desk lamp takes, which is why there was a spare in the house on the day of [[📌 Fit the lamp and call it finished]].
  - After [[🔄 Stairwell light]] in November I checked the count the same evening. Still two. The landing is not ours to light, but a bulb in the cupboard is quicker than a letter.

  Target is two. When one goes into a lamp, the next Saturday shop replaces it.
created: 2025-02-15
updated: 2025-11-22
demo: true
---

```sylvics-view
EntityDashboardHero
```
