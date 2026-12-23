---
type: retail
Status: Now and then
Type: Photo Lab
Location: '[[🏙️ Port Vellan|Port Vellan]], Tannery District, a counter inside the old dye works'
Price: 2
Rating: "4"
Departments:
  - name: Develop and scan, colour
    status: Five working days
  - name: Develop and scan, black and white
    status: A week, sometimes eight days
  - name: Film fridge
    status: Colour 400 and one black and white, most weeks
  - name: Negatives
    status: Kept in the envelope drawer until collected
  - name: Prints
    status: Twice a year, for Mum's fridge
Finds:
  - product: Colour film, 400, 36 exposures
    brand: Whatever is in the fridge
    price: "11"
  - product: Develop and scan, one roll
    brand: House
    price: "14"
  - product: Print, 10 by 15
    brand: Matt
    price: "0.60"
Session_Logs:
  - date: 2025-09-30
    cost: 14
    text: The Sarn Ridge roll, with the end of Slovenia on the front of it. Sandstone, then a lake, on one contact sheet.
  - date: 2025-05-26
    cost: 42
    text: Three rolls from Lisbon in one go. Diagnosed as holiday.
  - date: 2025-03-04
    cost: 14
    text: February's roll. Eleven frames of the estuary in fog, two of Pallet, the rest of nothing.
  - date: 2025-01-25
    cost: 11
    text: "Film only. Nothing to develop: January was dark."
Resources: []
Related_Files: []
Header_Schema:
- color: '#10b981'
  icon: 🚦
  label: How often
  key: Status
  type: select
  options:
  - Regular
  - Now and then
  - Seldom
  - Avoid
  formula: ''
  folder: ''
  hideZero: false
  subFormula: 'const f = p.Favorite === true || p.Favorite === ''true''; return f ? ''<span style="color:#f472b6;">♥ Favourite</span>'' : ''<span style="opacity:.35;" title="Not a favourite: click to change">♡</span>'';'
  subFields:
  - key: Favorite
    label: Favourite
    type: toggle
  subTitle: Favourite
- color: '#e5e7eb'
  icon: 🏷️
  label: Type
  key: Type
  type: select
  options:
  - Supermarket
  - Tech Store
  - Clothing Boutique
  - Hardware Store
  - Shopping Mall
  - Pharmacy
  - Bookstore
  - Bakery
  - Outdoor Gear
  - Photo Lab
  - Stationery
  - Record Shop
  - Second-hand
  - Pet Shop
  - Market
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📍
  label: Location
  key: Location
  type: text
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 💰
  label: Price
  key: Price
  type: price_tier
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ⭐
  label: Rating
  key: Rating
  type: stars
  options: []
  formula: ''
  folder: ''
  hideZero: false
  whenLabel:
    key: Status
    match: ^(Want to Go|Want to Visit|Wishlist|Planning|Bucket List)$
    label: Want it
    icon: 💭
Dashboard_Layout:
- color: '#10b981'
  icon: 📋
  label: Overview
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 📝
  label: MY TAKE
  key: Review
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#10b981'
  icon: 🛒
  label: SPECIALTY FINDS
  key: Finds
  type: sylvics_finds
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🗓️
  label: NEXT TIME
  key: Upcoming_Events
  type: sylvics_upcoming_events
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  itemName: PLAN
  itemNames: plans
  hideProgress: true
  hideDone: true
  noStretch: true
  slimEmpty: true
- color: '#10b981'
  icon: 🧾
  label: Details
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🏬
  label: DEPARTMENTS
  key: Departments
  type: sylvics_departments
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🗓️
  label: Log
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🗒️
  label: VISITS
  key: Session_Logs
  type: maintenance_log
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  countWord: visit written down
  countWords: visits written down
  totalWord: spent
  addLabel: + ADD A VISIT
  emptyText: No visit written down yet.
  addTitle: A visit
  editTitle: Edit the visit
  textLabel: What happened
  costLabel: Spent
  noStretch: true
- color: '#10b981'
  icon: 👤
  label: PEOPLE
  key: Companions
  type: link_list
  folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/👤 Contacts
  options: []
  options2: []
  width: 100%
  hideZero: true
  allowCreate: true
  noStretch: true
  hideEmpty: true
- color: '#10b981'
  icon: 📓
  label: IN THE JOURNAL
  key: ''
  type: journal_mentions
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  hideEmpty: true
- color: '#10b981'
  icon: 🔗
  label: Links
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🧺
  label: BOUGHT HERE
  key: ''
  type: link_table
  folder: ''
  options:
  - in=04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Ingredients
  - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Consumables
  - in=03 - Areas/7. 🎨 Recreation/1. 🪁 Hobbies/Gear
  - skip=Masterpage
  - direction=in
  - column=Item:file
  - column=Kind:folder
  - sort=folder
  - limit=30
  - empty=Nothing names this store yet.
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  hideEmpty: true
- color: '#10b981'
  icon: 📚
  label: RESOURCES
  key: Resources
  type: resource_grid
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  fill: true
  noStretch: true
- color: '#10b981'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  hideEmpty: true
  fill: true
  groupByKind: true
- color: '#10b981'
  icon: ⏹️
  label: END OF TABS
  key: ''
  type: end_tabs
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#10b981"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Establishments Masterpage]]"
sylvics-fullscreen: true
Review: |-
  *Fictional place.* A film and developing counter in the Tannery District: a fridge of film, a rack of paper envelopes, and one man who writes your surname on the roll in marker and never asks you to spell it twice.

  It exists in my life because of [[🪁 Film photography]], which is one roll a month and more on trips, shot on a [[🎒 35 mm film camera]] that is older than I am and has no opinions.

  The deal is simple. Drop the roll, wait **five working days**, get an e-mail with the scans. The negatives wait in an envelope until I next walk past.

  The five days are the point. I spend my working life shortening feedback loops, and here is one I pay to keep long. By the time the scans come I have forgotten half the frames, so a third of every roll is a surprise, and about four pictures in thirty-six are worth keeping. That ratio has not improved in six years and I have stopped expecting it to.

  Lisbon was the test: **three rolls in a week**, dropped together on the Monday after we got back. He looked at the three canisters and said *holiday*, as a diagnosis.
Dashboard_Prefix: STORE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 📷
Resources_Urls: []
created: 2025-01-25
updated: 2025-09-30
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Shops.png
Upcoming_Events: []
Companions: []
---

```sylvics-view
EntityDashboardHero
```
