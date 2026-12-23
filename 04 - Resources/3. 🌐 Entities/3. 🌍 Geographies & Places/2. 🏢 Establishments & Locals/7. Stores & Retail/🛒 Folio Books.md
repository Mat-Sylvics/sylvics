---
type: retail
Status: "Regular"
Type: Bookstore
Location: '[[🏙️ Port Vellan|Port Vellan]], Lantern Row, four doors down from Lantern Coffee'
Price: 2
Rating: "5"
Departments:
  - name: Second-hand table
    status: Four euros each. Dangerous.
  - name: Non-fiction, ground floor
    status: "Systems, statistics, operations history: one good shelf of each"
  - name: Fiction, first floor
    status: Excellent, and under-visited by me
  - name: Philosophy
    status: Old translations of the Stoics, cheap
  - name: Orders
    status: Three days, a postcard when it arrives
  - name: Book tokens
    status: Sold and taken. Mum sends one every March.
Finds:
  - product: On Writing Well
    brand: New, paperback
    price: Birthday book token
  - product: The Remains of the Day
    brand: New, paperback
    price: "12"
  - product: Seneca, an old translation
    brand: Second-hand table
    price: "4"
  - product: How to Lie with Statistics
    brand: Second-hand table
    price: "4"
Session_Logs:
  - date: 2025-11-08
    cost: 0
    text: Looked, touched, bought nothing. Zinsser finished that morning, note not yet written, so the rule held.
  - date: 2025-10-27
    cost: 0
    text: Walked over at five for air. On Writing Well, paid for with the last of the birthday token.
  - date: 2025-09-17
    cost: 0
    text: Up the stairs for the reading group, straight past the table with my eyes forward.
  - date: 2025-04-26
    cost: 16
    text: The Remains of the Day, and one from the table that I am not listing.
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
  *Fictional place.* An independent bookshop on Lantern Row: two floors, a ladder, a cat that is not for sale, and a **second-hand table by the till that I regard as a hazard**. Everything on it is four euros and looks like something I meant to read in 2016.

  Most of what feeds [[🔹 Read 20 pages]] comes through this door. So did a fair share of the sixteen in [[🎯 Finish 16 books and keep notes on the ones that matter]], which is a goal I set at sixteen precisely because of what this shop did to me in 2023, when I planned fifty, bought about that many, read 31 and remembered four.

  The rule since then: **one book out per visit, and only if the last one has a note.** It mostly holds. The second-hand table is where it fails.

  The owner remembers what I bought last time and has a view on it. In October she sold me Zinsser and said *you will be annoyed for a week and then better*. Both happened.

  The shelf I walk past too quickly is fiction. [[🪁 Reading fiction]] managed one novel this year, and I bought it here in the spring and carried it unread to a lake in August.

  Upstairs is a room for readings, [[🪩 Folio Upstairs]], where our statistics reading group met in September. The chair I keep sitting in on the first floor is the reason [[🛠️ Reading corner lamp and chair]] exists as a plan.

  **Tips for next time**

  - **One out, and only if the last one has a note.** Say it on the pavement before going in.
  - Go on a weekday at five. On Saturday mornings I am four doors up at Lantern Coffee and supposed to be writing.
  - Ask her. Her hit rate is better than any list.
  - The token from Mum goes on something I would not buy myself. That was the deal, and Zinsser only just qualifies.
Dashboard_Prefix: STORE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 📚
Resources_Urls: []
created: 2025-01-04
updated: 2025-11-08
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Shops.png
Upcoming_Events: []
Companions: []
---

```sylvics-view
EntityDashboardHero
```
