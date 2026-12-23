---
type: realestate
Status: Seldom
Type: Apartment
Location: '[[🏙️ Port Vellan|Port Vellan]], University Quarter'
Ownership: Rented
Access:
  - credential: Green door
    value: Stiff. Shoulder, not key.
  - credential: Keys
    value: Handed back in 2019, all three
  - credential: Hall light
    value: Never off in six years. Nobody knew where the switch was.
Amenities:
  - name: Kitchen
    status: No door, ever. One table, five chairs, six people.
  - name: My room
    status: Top floor at the back, no desk, a view of chimneys
  - name: Rota
    status: Sunniva's, on the fridge, in three colours
  - name: Heating
    status: A meter that ate coins for the first three winters
  - name: Bikes
    status: In the hall, against your chair, wherever
Session_Logs:
  - date: 2019-08-31
    cost: 0
    text: Moved out. All three keys handed back, the hall light still on.
  - date: 2013-09-01
    cost: 0
    text: Moved in, top floor at the back. Sunniva had the room next door and a rota already drafted.
Companions:
  - "[[Sunniva Dahl]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/Flat-share on College Road - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/Flat-share on College Road - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/Flat-share on College Road - Photo 3.jpg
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
  label: AT HOME
  key: Session_Logs
  type: maintenance_log
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  countWord: entry
  countWords: entries
  totalWord: spent
  addLabel: + ADD AN ENTRY
  emptyText: Nothing written down yet.
  addTitle: Add an entry
  editTitle: Edit entry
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
Review: '*Fictional place.* A four-bedroom flat-share on College Road, on the edge of the University Quarter, where I lived from 2013 to 2019: the top two floors of a house with a green door, a landlord nobody met, and a kitchen that never had a door. Not a missing door. A doorway that had plainly never held one, between the kitchen and the hall, so that anything cooked was known to everyone at once.


  I moved in the year I started my first job and moved out six years later. In between, fourteen people had the other three rooms. [[Sunniva Dahl]] was the first and the best of them, three years in the room next to mine, and the reason the flat had a cleaning rota at all.


  **What happened there**

  - Two years of spreadsheets about late vans, done at the kitchen table because my room had no desk.

  - The eleven-page spec, finished at one in the morning with a housemate''s bike leaning on my chair, that came back with one line circled: [[🕰️ Leona''s red pen]].

  - A great many dinners for whoever happened to be in, which is how I learned to cook for an unknown number.

  - March 2019. That is written down elsewhere.


  In 2018 I went to a housewarming and argued with an architect about whether a kitchen needs a door. I had five years of evidence. He had a theory about thresholds. We live together now, in a flat whose kitchen has one.


  **What I took from it**


  - **A kitchen needs a door.** Settled, at least between the two of us.

  - A rota works only if somebody unembarrassed owns it. Sunniva did, and I have copied her on every team since.

  - I can work at any table. I would rather not.

  - On Tuesdays I pass the end of the road on my way to [[🏢 Vellan Open College]] and still look to see whether the hall light is on. It always is.'
Dashboard_Prefix: RESIDENCE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🚪
created: 2025-01-26
updated: 2025-02-02
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Residences.png
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
