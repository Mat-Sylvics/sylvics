---
type: retail
Status: Now and then
Type: Hardware Store
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick Row, the green shopfront'
Price: 1
Rating: "5"
Departments:
  - name: Fixings
    status: Singly, by the six, by the handful
  - name: Draught and weather strip
    status: By the metre, off the roll
  - name: Hand tools
    status: Few, good, behind the counter
  - name: Bulbs and fuses
    status: Bring the dead one
  - name: Advice
    status: One question, then the right drawer
  - name: Paint
    status: No. He points up the road.
Finds:
  - product: Wall plugs and screws for brick
    brand: Loose, in a paper twist
    price: Under 3
  - product: Foam draught strip
    brand: By the metre
    price: 1.10 a metre
  - product: Picture hooks, brass
    brand: Loose
    price: 0.40 each
  - product: Lamp bulb, small screw
    brand: Whatever is in the drawer
    price: "3"
Session_Logs:
  - date: 2025-10-25
    cost: 7
    text: More strip, for the office window. I had under-measured again, by less.
  - date: 2025-10-18
    cost: 14
    text: Draught strip for the bedroom and living-room sashes. Gap drawn on the receipt.
  - date: 2025-05-02
    cost: 0
    text: Brought the wrong cable tray in. The tray was innocent.
  - date: 2025-03-28
    cost: 6
    text: Plugs, screws and a masonry bit, the day before the shelving went up.
Resources:
- '[[🧪 Phone out of the bedroom for thirty days]]'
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
  *Fictional place.* A hardware shop on Fennick Row that has not changed its layout since the sons were the sons. Wooden drawers to the ceiling, a brown coat behind the counter, and a pair of brass scales still in use.

  They **sell screws singly**. You say what you are fixing to what, and a man goes to a drawer and comes back with six of the right thing in a paper twist. I had forgotten shops could work like this. The big shed out by the ring road sells the same screws in boxes of two hundred, so that you can own 194 screws for ever.

  They got two projects of mine over the line.

  **[[🛠️ Home office in the spare room]], spring.** Wall plugs and screws for the shelving, the right ones for a brick tenement wall, after I described the wall and was asked one question about the plaster. The shelving went up on 29 March and has not moved. I also brought in the cable tray that did not fit. He measured it, measured my sketch, and told me kindly that the tray was fine and my drawing was 4 cm out. That mistake cost three weeks and he solved it in a minute.

  **[[🛠️ Draught-proof the windows]], October.** Foam strip by the metre, cut from a roll, for sash windows that are older than anyone in the building except Edith. Two Saturdays. He drew the profile of the gap on the back of the receipt so I would buy the right thickness.

  Jonas, who draws everything to scale, considers this the best shop in the city, and for once we agree without a discussion.

  **Tips for next time**

  - **Describe the wall, not the screw.** He knows the screw.
  - Bring the broken or wrong thing with you. It saves the second trip.
  - Measure twice, and then let Jonas measure.
  - Closed from 12:30 to 14:00 and all of Sunday, like a civilised shop.
Dashboard_Prefix: STORE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🔩
Resources_Urls: []
created: 2025-03-08
updated: 2025-10-25
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Shops.png
Upcoming_Events: []
Companions: []
---

```sylvics-view
EntityDashboardHero
```
