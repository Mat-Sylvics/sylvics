---
type: retail
Status: Now and then
Type: Outdoor Gear
Location: '[[🏙️ Port Vellan|Port Vellan]], Marsh End, across the road from Chalkline'
Price: 3
Rating: "4"
Departments:
  - name: Climbing shoes
    status: Good range, better fitting advice
  - name: Chalk, tape, brushes
    status: By the till, which is where they get you
  - name: Ropes and hardware
    status: Not yet. Perhaps never.
  - name: Resoling
    status: Sent away, about three weeks
  - name: Guidebooks
    status: One for Sarn Ridge, in the wall's library, so I did not buy it
  - name: Noticeboard
    status: Lifts to the edge, partners wanted, a kayak
Finds:
  - product: Chalk bag, plain grey
    brand: No name worth recording
    price: "22"
  - product: Finger tape, 1.25 cm
    brand: Zinc oxide
    price: "4"
  - product: Chalk block
    brand: Loose, in a paper bag
    price: "3"
  - product: Boar's hair brush
    brand: Wooden handle
    price: "7"
Session_Logs:
  - date: 2025-10-11
    cost: 0
    text: Asked about a resole. Three weeks. Took the shoes to Fennick Row.
  - date: 2025-09-13
    cost: 22
    text: Chalk bag for Sarn Ridge. Stood by the helmets for a while and left them there.
  - date: 2025-03-22
    cost: 4
    text: Finger tape, a week after the pop. The assistant asked which pulley, as though asking which tram.
  - date: 2024-03-16
    cost: 0
    text: Second pair of shoes, the ones for my feet. Price is in the gear note.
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
  *Fictional place.* A climbing and outdoor shop across the road from the wall, which is either convenient or predatory depending on the week. Ropes on drums, a wall of shoes, a bench worn smooth by people trying on things half a size too small.

  I have bought two things of consequence here.

  The first was my second pair of [[🎒 Climbing shoes]], in March 2024, after a fitting that took fifty minutes and one honest sentence from the assistant: *those are for the climber you want to be, these are for your feet*. I bought the ones for my feet.

  The second was a [[🎒 Chalk bag]], on 13 September, a week before Sarn Ridge. Indoors I had used the wall's communal buckets for three years. Outdoors there are no buckets. It cost 22 euros and is the only piece of kit in [[📂 First outdoor climbing weekend at Sarn Ridge]] that I own outright: the helmet was Caleb's and the crash pad was a shared hire.

  **They resole**, which matters. The shoes go away by post to a workshop and come back in about three weeks. In October I did not have three weeks, so mine went to the cobbler on Fennick Row instead, and I felt disloyal walking past this window with the bag.

  The prices are what they are. I come with a list and leave by the door I came in.

  **Tips for next time**

  - **Come with a list.** The bench is comfortable on purpose.
  - Try shoes in the afternoon, after climbing, when feet are honest.
  - Book a resole a month before a trip, not a week.
  - The noticeboard is how half the wall gets to Sarn Ridge. Read it.
Dashboard_Prefix: STORE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🪢
Resources_Urls: []
created: 2025-01-18
updated: 2025-10-11
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Shops.png
Upcoming_Events: []
Companions: []
---

```sylvics-view
EntityDashboardHero
```
