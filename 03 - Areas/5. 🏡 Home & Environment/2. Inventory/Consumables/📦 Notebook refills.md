---
tags:
  - consumable
  - home/inventory
sylvics-up: "[[2. Consumables Hub]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Inventory_Count: 40
Target_Quantity: 25
Price: 0.04
Unit: cards
Status: In Stock
Reorder_Link: ""
Consumable_Data: Plain **A6 index cards**, packs of 100.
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
syl-icon: 🗂️
Notes: |-
  The cards for [[🔹 Plan tomorrow's first task]]. One line, one card, left on the keyboard at shutdown.

  I filed this under *Notebook refills* in January, when I thought I would use a notebook. I use cards. The title stays, because renaming things is on the itch list and the itch list is not to be acted on.

  - A pack of 100 from [[🛒 Paper Lantern]] costs 3.90 and lasts about five months of workdays.
  - The used ones go in a shoebox on the shelf in the office ([[📂 Home office in the spare room]] gave the shoebox a home). 158 cards this year, and I have not reread one.
  - Reorder at 25: a month of warning.
created: 2025-01-26
updated: 2025-11-29
demo: true
---

```sylvics-view
EntityDashboardHero
```
