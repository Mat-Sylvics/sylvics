---
type: retail
Status: "Regular"
Type: Market
Location: '[[🏙️ Port Vellan|Port Vellan]], Saltmarket, the covered hall on the square'
Price: 2
Rating: "5"
Departments:
  - name: Vegetables, stall under the clock
    status: The default. Leeks from October to March.
  - name: Eggs
    status: A dozen a week, own box
  - name: Fish counter
    status: Sardines when they have them, lunch when I am hungry
  - name: Cheese
    status: Before Averley, and at Christmas
  - name: Refill stall
    status: Washing-up liquid, bring the bottle
  - name: Flowers
    status: Jonas, not me
Finds:
  - product: Eggs, a dozen
    brand: The stall with the handwritten sign
    price: "4.80"
  - product: Leeks, by the bunch
    brand: Under the clock
    price: "2.20"
  - product: Sardines, fresh
    brand: Fish counter
    price: By weight
  - product: Pickled herring in a tub
    brand: Fish counter
    price: "3.50"
Session_Logs:
  - date: 2025-12-20
    cost: 60
    text: Cheese and the good coffee for Christmas Eve at Mum's, plus the week.
  - date: 2025-11-01
    cost: 66
    text: The week's shop. Lunch standing up at the fish counter.
  - date: 2025-08-09
    cost: 68
    text: Leeks in both hands, Ines on the phone from a lake.
  - date: 2025-03-15
    cost: 71
    text: Shopped one-handed, an hour after the finger. Bought too much out of shock.
  - date: 2025-01-04
    cost: 73
    text: First Saturday of the year. Soup vegetables, eggs, a resolution about bringing the bottle.
Resources:
- '[[💸 Fennick food bank]]'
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
  *Fictional place.* The covered food market that gives its neighbourhood a name: an iron and glass hall from the 1890s, about sixty stalls, a floor that is always slightly wet, and the best argument I know for living in [[🏙️ Port Vellan]] rather than somewhere with better weather.

  This is **the Saturday shop after climbing**. Chalkline at eleven, the tram back, and by half past one I am here with chalk still under my nails and two cloth bags. The order has not changed in three years:

  1. Vegetables from the stall under the clock, whatever looks best. That decides the week's [[🥘 Saturday market soup]].
  2. [[🍅 Eggs]] from the woman with the handwritten sign, a dozen, in a box I bring back.
  3. Fish counter, and lunch standing up at it if there is a queue worth joining.
  4. The refill stall for washing-up liquid, when the bottle is in the bag, which is one week in three.
  5. Cheese only before a visit to Mum.

  A normal Saturday is between 55 and 75 euros and covers most of the week.

  > [!note]
  > **9 August, 14:10.** I was standing by the leeks with a bag in each hand when Ines rang from a lake to say she was engaged. I sat down on an upturned crate that belonged to somebody. The stallholder let me.

  The roof leaked over the fish aisle for most of the winter and was mended by summer: [[🗞️ Saltmarket Hall roof repair finished]]. Emil buys here at 07:00 and says I come at the wrong time of day. He is right and I am not changing.

  **When:** Saturdays, through the doors at about 13:30.
Dashboard_Prefix: STORE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🥬
Resources_Urls: []
created: 2025-01-04
updated: 2025-12-20
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Shops.png
Upcoming_Events: []
Companions: []
---

```sylvics-view
EntityDashboardHero
```
