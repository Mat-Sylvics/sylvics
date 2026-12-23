---
type: realestate
Status: Home
Type: Apartment
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick'
Ownership: Rented
Access:
  - credential: Spare key
    value: With Edith on the second floor. Hers is on our hook, red tag.
  - credential: Street door
    value: Sticks in wet weather. Lift the handle, then push.
  - credential: Bike store
    value: In the yard, green door, key on the blue ring
  - credential: Meter cupboard
    value: Ground floor, left of the stairs. Ours is the third meter.
  - credential: Stairwell light
    value: On a timer that gives you two floors of the three
  - credential: Landlord
    value: By e-mail only. A reply within a week, usually on a Sunday.
Amenities:
- name: Size
  status: 74 square metres, third floor, no lift
- name: Second bedroom
  status: Office since 14 June 2025
- name: Balcony
  status: 'Narrow, faces the yard: herbs and one chair'
- name: Heating
  status: District heating to the radiators; the bathroom valve replaced in December 2025
- name: Windows
  status: Old sashes; draught strips fitted in October
- name: Stairs
  status: Fifty-four of them. The desk remembers each one.
- name: Cat shelf
  status: Living-room window, permanently occupied
Session_Logs:
- date: 2025-12-15
  text: Heating back in the bathroom. Henrik's plumber, eleven days after the first e-mail.
- date: 2025-11-09
  text: 'Edith fell on the dark stairs: unhurt, furious. E-mailed Henrik about the stairwell light that evening.'
- date: 2025-10-26
  text: Smoke alarm batteries on the clock-change Sunday. Jonas on the chair, me holding the chair.
- date: 2025-10-18
  text: Started the draught strips. The bedroom sash first, because that is the one we feel.
- date: 2025-06-14
  text: Lamp fitted. The spare room is an office, three months after it was started.
- date: 2025-04-05
  text: The desk came up three floors with Theo, having got as far as the kerb in Farid's car.
- date: 2025-04-04
  text: First Friday at ours. Theo and Marisol brought bread and a pot of something with chickpeas. Lost to the same card.
- date: 2025-03-29
  text: Wall shelving up, eight days after Henrik said yes.
- date: 2025-01-18
  text: Jonas built the window shelf. Pallet walked past it.
Companions:
- '[[Jonas Reuter]]'
- '[[Henrik Solvang]]'
- '[[Edith Brouwer]]'
- '[[Theo Lindqvist]]'
- '[[Marisol Pérez]]'
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/Flat on Lindgate Street - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/Flat on Lindgate Street - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/12. Residences & Real Estate/Flat on Lindgate Street - Photo 3.jpg
Resources:
- '[[Asking Henrik for a repair]]'
- '[[Who does which chore]]'
- '[[Where the important things are]]'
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
Review: '*Fictional place.* The third-floor flat in Fennick where [[Jonas Reuter]] and I have lived since 2021: 74 square metres, two bedrooms, a narrow balcony over the yard and no lift. Rented from [[Henrik Solvang]], who owns the building and is fair, slow and careful with money, in that order. The street is named here and the number is not, on purpose.


  **The rooms**

  - *Kitchen*: has a door, which was the first thing the two of us ever argued about. The table is where the writing happens.

  - *Living room*: west light, the record player, and the shelf from [[🛠️ Window shelf for the cat]], which Pallet ignored for a month and has not left since.

  - *Bedroom*: the phone has slept in the hall since February, mostly.

  - *Second bedroom*: a box store until the spring and my office since 14 June ([[🛠️ Home office in the spare room]]). On Mondays and Fridays it is [[☕ Desk in the spare room]].

  - *Balcony*: wide enough for one chair and the herbs.


  **How it runs**

  - Rent is 1,440 a month from the joint account, split evenly. [[🧾 Water]] comes quarterly.

  - [[Edith Brouwer]] on the second floor holds our spare key and we hold hers. She feeds Pallet and waters the balcony when we travel. The key was cut at [[🔧 Keys & Locks on Lindgate Street]].

  - [[🔄 Clean the windows]] in April and October, argued about both times. [[🔄 Smoke alarm batteries]] on the clock-change Sunday.

  - Henrik answers within a week. The boiler valve in December took eleven days, every one of them with a cold bathroom.


  > [!note] What it is not

  > Ours. That is the whole of [[❓ Buy a flat with Jonas or keep renting]], and the reason there are two other flats in this folder.


  **Tips for next time**


  - **E-mail Henrik on the day**, with a photograph. His week starts when he reads it, not when the thing breaks. See [[🔄 Stairwell light]].

  - Anything wider than 80 centimetres goes up on its side. Measure the turn on the second landing first.

  - Leave the travel note for Edith on the kitchen table, not on the door: food, the balcony, where we are.

  - [[Tenancy agreement summary]] has the notice period and what we are allowed to drill into.'
Dashboard_Prefix: RESIDENCE
Dashboard_Prefix_Color: "#6fd5b3"
syl-icon: 🏠
created: 2025-01-05
updated: 2025-12-15
demo: true
Favorite: false
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Establishments - Residences.png
Upcoming_Events:
- text: Draught strips on the sashes again, before next winter
  completed: false
---

```sylvics-view
EntityDashboardHero
```
