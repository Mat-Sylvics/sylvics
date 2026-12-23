---
tags:
  - routine
  - home/maintenance
Status: Active
Next_Due: 2026-01-04
Recurrence: 1 month
Checklist:
  - text: Reconcile the month in the budget sheet
    completed: false
  - text: Receipts and invoices into the year's folder
    completed: false
  - text: Close last month's budget note, open the next
    completed: false
  - text: "Side-income log: anything invoiced, anything paid"
    completed: false
  - text: "Post: open it all, shred or file"
    completed: false
cssclasses:
  - dashboard
sylvics-fullscreen: true
sylvics-up: "[[1. Chore Masterpage]]"
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#fdba74"
Header_Schema:
  - color: "#fdba74"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Paused
    formula: ""
    folder: ""
    hideZero: false
Notes: First Sunday of the month, one hour. Check the fund transfer, do not make it; anything freelance goes in Viktor's one folder.
Background: |-
  First Sunday of the month. It is the long version of the [[🔹 Sunday money check]]: the weekly ten minutes keep the categories straight, and this hour closes the month.

  - The numbers live in the budget sheet. The month's budget note gets its *what happened* paragraph here.
  - Anything to do with the workshops, the sponsored slots or the essay goes into one folder for [[Viktor Halasz]], who asked in May for *one folder, not a story*.
  - The transfer to the sabbatical fund is checked, not made, on this day. It is made when the money arrives.

  I used to do this quarterly, which meant doing it in a bad mood.

  ### Done log

  - **7 December 2025**: November closed. Fund at 17,250 at the end of the month, 750 short.
  - **2 November 2025**: October closed. The laptop sits in Home and came from the buffer, so the fund line is untouched.
  - **5 October 2025**: September closed. Sent Viktor the sponsorship invoices as he asked.
  - **4 May 2025**: April closed, late. The vet bill has its own line and I looked at it for a while.

  Where each paper goes afterwards: [[Where the paper documents are kept]].
Dashboard_Layout:
  - color: "#fdba74"
    icon: ☑️
    label: STEPS
    key: ""
    type: Routine Engine
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 📝
    label: NOTES
    key: Background
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 🧰
    label: EQUIPMENT AND SUPPLIES
    key: ""
    type: link_table
    folder: ""
    options:
      - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Assets
      - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Consumables
      - direction=both
      - column=Item:file
      - column=In:folder
      - column=Status:Status
      - sort=folder
      - limit=12
      - empty=No owned item or supply is linked yet.
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#fdba74"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Inherit_Blueprint: ""
Dashboard_Prefix: CHORE
Dashboard_Prefix_Color: "#fed7aa"
syl-icon: 🗃️
created: 2025-01-05
updated: 2025-12-07
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
