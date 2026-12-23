---
tags:
  - consumable
  - home/inventory
sylvics-up: "[[2. Consumables Hub]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Inventory_Count: 1
Target_Quantity: 2
Price: 11.5
Unit: bags
Status: Low Stock
Reorder_Link: ""
Consumable_Data: "250 g bags, medium roast, **whole beans**: I grind at home for the stovetop pot."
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
To_Buy: true
Dashboard_Prefix: CONSUMABLE
Dashboard_Prefix_Color: "#fed7aa"
syl-icon: 🫘
Notes: |-
  One bag open, none behind it. **Target is two**, because running out on a gym morning at 05:50 is a problem I can prevent on a Saturday.

  - Bought at [[☕ Lantern Coffee]], from the shelf by the till, on Saturday mornings. Marek Zielinski grinds a bag coarser for me if I ask, and judges me slightly.
  - A 250 g bag lasts about twelve days in the [[📦 Stovetop coffee pot]] at two cups a day.
  - Two cups, none after 14:00: [[💊 Coffee, counted]].

  Caleb says it tastes like a tyre fire. Caleb drinks tea from a flask.
created: 2025-01-12
updated: 2025-12-20
demo: true
Store: "[[☕ Lantern Coffee]]"
Stock_Unit: bag
---

```sylvics-view
EntityDashboardHero
```
