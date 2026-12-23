---
type: accommodation
Status: Planning
Type: Friend's place
Location: '[[🏙️ Copenhagen|Copenhagen]], Noor''s flat'
Rating: "3"
Review: '**Planned, not booked, and not a guest house.** The spare room in the flat [[Noor Haddad]] moved into in October, for [[✈️ Copenhagen to see Noor]] in February 2026. I have not seen it. Everything below is her testimony, taken from voice notes.


  What Noor says there is:


  - *A sofa bed.* She has slept on it once to test it and reports that it is a sofa first and a bed on appeal.

  - *A radiator that works.* She said this twice, in the tone of someone who has learned not to assume.

  - A window onto a courtyard full of bicycles.

  - Her overflow bookshelves, so I will be sleeping among proof copies.


  What there is not: a door that closes all the way, and curtains. The curtains are promised.


  > [!note]

  > The rate is rye bread from the Bakehouse and a printed draft she can write on. I consider this the best-value booking in the vault.


  I know nothing else about [[🏙️ Copenhagen]] yet. This note gets a proper review in February. Until then the rating is a **provisional three**, the midpoint, given on testimony alone: one sofa bed under appeal, one radiator confirmed twice.'
Logistics:
- fact: Dates
  value: Three nights in February 2026; 20 to 23 pencilled, to be confirmed in January
- fact: Cost
  value: None
- fact: Host
  value: Noor, and Kwame Mensah when he is not on a job
- fact: From the station
  value: She will meet the train, she says, on a bicycle, which raises questions about my bag
- fact: Status
  value: Waiting on her publishing calendar
Amenities:
  - name: Sofa bed
    status: Yes, reportedly
  - name: Radiator
    status: Works. Confirmed twice
  - name: Curtains
    status: Promised
  - name: Door
    status: Closes most of the way
  - name: Editor on site
    status: "Yes"
Resources:
- '[[🗓️ Visit Noor in Copenhagen]]'
Related_Files: []
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Noor's spare room in Copenhagen - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Noor's spare room in Copenhagen - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Noor's spare room in Copenhagen - Photo 3.jpg
Header_Schema:
- color: '#f43f5e'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - Planning
  - Booked
  - Staying
  - Stayed
  - Cancelled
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
  - Hotel
  - Guest House
  - Rented flat
  - Hostel
  - Cabin
  - Friend's place
  - Resort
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
  icon: ⭐
  label: Rating
  key: Rating
  type: stars
  options: []
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: 🧳
  label: LOGISTICS
  key: Logistics
  type: sylvics_logistics
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: 🛎️
  label: AMENITIES
  key: Amenities
  type: sylvics_amenities
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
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
- color: '#f43f5e'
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
- color: '#f43f5e'
  icon: ✈️
  label: TRIPS
  key: ''
  type: link_table
  folder: ''
  options:
  - in=04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels
  - skip=Masterpage
  - direction=in
  - column=Trip:file
  - column=Status:Status
  - column=Purpose:Purpose
  - column=Departure:Departure
  - sort=Departure
  - order=desc
  - limit=20
  - empty=No trip links this place yet.
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#f43f5e'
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
- color: '#f43f5e'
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
  noStretch: true
  fill: true
- color: '#f43f5e'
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
  notInText: true
  hideEmpty: true
  fill: true
- color: '#f43f5e'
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
Dashboard_Header_Color: "#f43f5e"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
tags:
  - accommodation
  - lodging
sylvics-up: "[[0. Travel Masterpage]]"
Dashboard_Prefix: ACCOMMODATION
Dashboard_Prefix_Color: "#fda4af"
syl-icon: 🛋️
Resources_Urls: []
created: 2025-11-09
updated: 2025-12-14
demo: true
Upcoming_Events:
- text: A rye loaf from the Bakehouse, bought the morning I leave
  completed: false
- text: A printed draft of the first issue of 2026, double spaced
  completed: false
- text: Earplugs, because courtyards echo
  completed: false
- text: Ask Noor what she misses that fits in a bag
  completed: true
---

```sylvics-view
EntityDashboardHero
```
