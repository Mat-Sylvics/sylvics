---
type: realestate
Status: "Regular"
Type: Townhouse
Location: '[[🏙️ Port Vellan|Port Vellan]], Harrow Hill'
Ownership: Friend
Access:
  - credential: Bell
    value: Works. Theo checked.
  - credential: Bikes
    value: Through the side passage into the yard. Jonas forgets his lights and borrows theirs.
  - credential: Shoes
    value: Off at the door. Marisol's rule, enforced by Theo.
  - credential: Getting home
    value: Downhill all the way, which after midnight is the best thing about Harrow Hill
Amenities:
  - name: Dining table
    status: "Seats six, plays four: the games table"
  - name: Games shelf
    status: Alphabetical. Do not reshelve.
  - name: Cellar
    status: Wine, tools, and a great many flattened boxes
  - name: Yard
    status: Bikes, and the allotment overflow in August
  - name: Spare room
    status: Becoming a nursery over the winter
Session_Logs:
- date: 2025-12-05
  text: Games night and Theo's birthday. Ninth loss of the year. Card delivered.
- date: 2025-11-07
  text: Marisol came in from a late shift halfway through the rules. Theo won everything that could be won by one person.
- date: 2025-10-03
  text: They are expecting in January. Lost, and nobody cared.
- date: 2025-07-04
  text: Windows open, a warm night. Lost.
- date: 2025-05-02
  text: Lost on the last card. Theo checked the rule.
- date: 2025-03-07
  text: Lost. Theo blames my logistics.
- date: 2025-02-07
  text: Lost with two turns to spare, which Theo recorded as progress.
- date: 2025-01-03
  text: Lost again and stayed past one.
- date: 2024-12-31
  text: Saw the year in. Home late.
Companions:
- '[[Theo Lindqvist]]'
- '[[Marisol Pérez]]'
- '[[Jonas Reuter]]'
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/Theo and Marisol's house - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/Theo and Marisol's house - Photo 2.jpg
Resources: []
Related_Files: []
Resources_Urls: []
Header_Schema:
- color: '#10b981'
  icon: 🚦
  label: How often
  key: Status
  type: select
  options:
  - Home
  - Regular
  - Now and then
  - Seldom
  - Avoid
  formula: ''
  folder: ''
  hideZero: false
  subFormula: 'const f = p.Favorite === true || p.Favorite === ''true''; const fav = f ? ''<span style="color:#f472b6;">♥ Favourite</span>'' : ''<span style="opacity:.35;" title="Not a favourite: click to change">♡</span>''; const s = v => v && v.toISODate ? v.toISODate() : v instanceof Date ? v.toISOString().slice(0, 10) : String(v || '''').slice(0, 10); const L = (p.Session_Logs || []).map(l => s(l && l.date)).filter(x => /^\d{4}-\d{2}-\d{2}$/.test(x)).sort(); if (!L.length) return fav; const [y, m, d] = L[L.length - 1].split(''-'').map(Number); return fav + ''<span style="opacity:.55;"> · last entry '' + d + '' '' + [''Jan'',''Feb'',''Mar'',''Apr'',''May'',''Jun'',''Jul'',''Aug'',''Sep'',''Oct'',''Nov'',''Dec''][m - 1] + '' '' + y + ''</span>'';'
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
  - House
  - Apartment
  - Condo
  - Townhouse
  - Airbnb
  - Commercial
  - Other
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🔑
  label: Ownership
  key: Ownership
  type: select
  options:
  - Owned
  - Rented
  - Friend
  - Family
  - For sale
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
  icon: 🛎️
  label: AMENITIES
  key: Amenities
  type: sylvics_amenities
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  noStretch: true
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
  icon: 🔐
  label: GETTING IN
  key: Access
  type: sylvics_access
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 📷
  label: PHOTOS
  key: Gallery
  type: gallery
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  hideEmpty: true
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
  fill: true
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
  icon: 🏠
  label: HOUSEHOLD
  key: ''
  type: link_table
  folder: ''
  options:
  - in=03 - Areas/4. 💰 Finances/2. Expenses/2. Bills
  - in=03 - Areas/4. 💰 Finances/2. Expenses/1. Subscriptions
  - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Assets
  - in=03 - Areas/5. 🏡 Home & Environment/2. Inventory/Consumables
  - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Periodic Chores
  - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Periodic Repairs
  - in=03 - Areas/5. 🏡 Home & Environment/3. Maintenance & Operations/Improvement Projects
  - direction=both
  - column=Note:file
  - column=In:folder
  - column=Next date:Renewal_Date|Next_Due
  - sort=folder
  - limit=30
  - empty=No bill, routine or item is linked to this place yet.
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
  width: 100%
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
  width: 100%
  hideZero: false
  allowCreate: true
  hideEmpty: true
  fill: true
  groupByKind: true
  notInText: true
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
Review: '*Fictional place.* A narrow terraced house halfway up Harrow Hill, three floors and a cellar, belonging to [[Theo Lindqvist]] and [[Marisol Pérez]]. Theo is a structural engineer and the house shows it: nothing wobbles, and he can tell you what every wall is doing.


  It is where the **first Friday of the month** happens. [[🗓️ First-Friday board games]]: Theo hosts, [[Jonas Reuter]] brings the wine, pizza is ordered from [[🍽️ Forno Rosso]] before a single box is opened, and the evening ends with [[🎒 The co-operative game nobody has won]] and another loss for the score sheets he keeps in the dresser. Nine this year. I talk to Marisol while the other two read rules. She is the person I talk to at parties, and this is a party of four.


  We also saw the year in here, and I slept it off until nine.


  At the October night they told us there is a baby due in January. The games table is the dining table, and the dining table is about to become something else, so nobody knows what first Fridays look like after December. Theo says nothing will change. Marisol looked at him the way a doctor looks at a confident patient.


  - The courgettes in August come from [[🌳 Harrow Hill allotments]] and cannot be refused.

  - Theo''s squash club is further up the hill: [[🏋️ Harrow Hill Racquets]].'
Dashboard_Prefix: RESIDENCE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🧩
created: 2025-01-04
updated: 2025-12-06
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Residences.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
