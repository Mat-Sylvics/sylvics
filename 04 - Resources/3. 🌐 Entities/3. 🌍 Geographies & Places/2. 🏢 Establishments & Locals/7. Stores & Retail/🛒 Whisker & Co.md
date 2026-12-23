---
type: retail
Status: Now and then
Type: Pet Shop
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick Row, between the pharmacy and the cobbler'
Price: 2
Rating: "4"
Departments:
  - name: Cat food
    status: The fish pouches, 85 g, and the 2 kg dry bag
  - name: Litter
    status: Wood pellet, 10 litres
  - name: Toys
    status: Bought twice. Ignored twice. She prefers the box.
  - name: Advice
    status: Good, and occasionally from the parrot
Finds:
  - product: Fish pouch, 85 g
    brand: The only one she accepts
    price: "1.40"
  - product: Wood pellet litter, 10 l
    brand: Plain sack
    price: "8.50"
  - product: Dry food, 2 kg
    brand: Same make
    price: "13"
Session_Logs:
  - date: 2025-12-20
    cost: 36.5
    text: Twenty pouches for Edith before Christmas, and the month's litter.
  - date: 2025-08-22
    cost: 28
    text: Twenty pouches, counted on the counter, the day before Slovenia.
  - date: 2025-05-16
    cost: 36.5
    text: Pouches up to twenty for Lisbon, plus litter. Carried home against my hip.
  - date: 2025-04-17
    cost: 14
    text: Ten of the softer pouches, already put aside for her before I asked.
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
  *Fictional place.* A small pet shop on Fennick Row with a bell on the door and a parrot that is, I am told, not a pet but a colleague.

  This is **Pallet's only brand loyalty**, and so by extension mine. She arrived in 2022 already certain about what she would and would not eat, and what she will eat is one make of fish pouch that the supermarket does not stock. So: [[📦 Cat food]] from here, counted in pouches, restocked when the cupboard gets down to six. I have tried the alternatives. She looked at the bowl and then at me, for some time.

  [[📦 Cat litter]] comes from here too, once a month, in a 10-litre bag that I carry home against my hip like a toddler.

  Since the teeth came out in April she gets the softer pouches, which the owner had put aside before I asked, because the vet in Marsh End had mentioned it. This neighbourhood runs a small intelligence service on behalf of my cat.

  Before any trip the count goes up to twenty, for Edith.
Dashboard_Prefix: STORE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🐾
Resources_Urls: []
created: 2025-01-11
updated: 2025-12-22
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Shops.png
Upcoming_Events: []
Companions: []
---

```sylvics-view
EntityDashboardHero
```
