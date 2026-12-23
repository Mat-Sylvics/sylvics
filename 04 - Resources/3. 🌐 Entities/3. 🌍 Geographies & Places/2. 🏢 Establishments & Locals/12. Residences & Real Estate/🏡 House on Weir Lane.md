---
type: realestate
Status: "Regular"
Type: Townhouse
Location: '[[🏙️ Averley|Averley]], Weir Lane'
Ownership: Family
Access:
  - credential: Spare key
    value: With Odile Marchetti, two streets away. Not under the flowerpot.
  - credential: Front door
    value: Never used. Everyone comes round the back.
  - credential: Back gate
    value: Lifts off its latch if you know the angle
  - credential: Heating
    value: Off at 22:00. Nobody has ever found the override.
Amenities:
  - name: Back bedroom
    status: One single bed; the bookshelf exactly as I left it
  - name: Front room
    status: Sofa bed, sleeps two, sags towards the wall
  - name: Kitchen
    status: Hers. You are given a job, not a choice of job.
  - name: Garden
    status: "Runs towards the river: the path she walked on Christmas Day"
  - name: Stairs
    status: Steep and narrow, which was the hard part of June
  - name: Kitchen knives
    status: Decorative. Bring the good one, wrapped.
Session_Logs:
  - date: 2025-12-24
    cost: 0
    text: Christmas, four days. Wrote down the stew at the stove, over her objection that there are no quantities.
  - date: 2025-06-20
    cost: 0
    text: Second weekend after the knee. Cleaned her kitchen to Vivaldi. Was not thanked and was not stopped.
  - date: 2025-06-06
    cost: 0
    text: First weekend after the operation. Visiting hours, then the house without her in it.
  - date: 2025-04-18
    cost: 0
    text: Easter. Her soup within an hour of the train.
Companions:
- '[[Agnes Castellan]]'
- '[[Ines Castellan]]'
- '[[Mateo Varga]]'
- '[[Jonas Reuter]]'
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/House on Weir Lane - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/House on Weir Lane - Photo 3.jpg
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
Review: |-
  *Fictional place.* The terraced house in [[🏙️ Averley]] where I grew up and where [[Agnes Castellan]] still lives: two rooms up, two down, a kitchen built on at the back and a garden that runs towards the river. Ten minutes on foot from [[🚉 Averley Station]], and she will be on the platform anyway.

  Nothing in it has moved since I left, and everything is slightly smaller. The school reports are in the dresser. My father's chair is by the window, and nobody sits in it or mentions that nobody sits in it. The clippings she posts to me are cut out at the kitchen table with the good scissors.

  **Who sleeps where**
  - *My mother*: the front bedroom.
  - *Jonas and me*: the back bedroom, which [[Ines Castellan]] and I shared until I was sixteen. One single bed is left. It holds two adults if neither turns over.
  - *Ines and Mateo*: the sofa bed in the front room.
  - *Odile Marchetti*: her own house two streets away, arriving before anyone is dressed.

  **The year here**
  - Easter, 18 to 21 April, and the reading morning at [[🏛️ Averley Public Library]].
  - Two weekends in June after the knee, when Odile had moved in and the house ran on her timetable. One of them is in [[🕯️ Sitting in a hospital corridor in Averley]].
  - [[✈️ Christmas in Averley]], 24 to 27 December, when [[🥘 Agnes's beef and barley stew]] finally got written down. On Christmas Day she walked to the river without the stick.

  > [!note] The spare key
  > It is **not** under the flowerpot by the back door. It has not been there for years, and every one of us still checks. Odile has it.
Dashboard_Prefix: RESIDENCE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🏘️
created: 2025-01-12
updated: 2025-12-28
demo: true
Favorite: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Residences.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
