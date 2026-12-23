---
type: accommodation
Status: Stayed
Type: Rented flat
Location: '[[🏙️ Edinburgh|Edinburgh]], Old Town'
Rating: "4"
Review: |-
  *Fictional flat; the Old Town is real.* Three nights in [[🏙️ Edinburgh]] in May 2023 with Noor and Sunniva, for [[✈️ Edinburgh with Noor and Sunniva]].

  A rented flat up a turnpike stair in the Old Town: three bedrooms of very unequal size, a kitchen with a table for exactly three, and **one bathroom between us, negotiated peacefully.**

  The treaty, drafted by Sunniva on the first evening and never written down:

  1. Noor showers at night, because she reads until one anyway.
  2. Sunniva has the first morning slot, because she is awake.
  3. I go last, and in exchange I got the big bedroom.

  It held for three days without a single knock on the door. Ten years ago in the flat-share it would have lasted until breakfast.

  The rest: thick walls, a window seat that Noor occupied with a pile of second-hand paperbacks, floorboards that announced everyone. On the Sunday Sunniva cooked for three in one pan and we sat at the small table until midnight.

  **My third** of the flat came to 140 euros.

  **Would I return?** Yes, with the same two people and the same rule about the bathroom.

  *We said we would do this every year.* It is January 2025 and we have managed it zero times since, so the honest question is not whether I would return to the flat but whether the three of us will book anything at all. I have written to both of them today.
Logistics:
- fact: Dates
  value: 5 to 8 May 2023, three nights
- fact: Cost
  value: 420 euros for the flat, 140 each
- fact: Booked by
  value: Sunniva, who also ran the spreadsheet
- fact: Stairs
  value: A spiral, four turns, no lift
- fact: Bedrooms
  value: One large, one sensible, one cupboard with a window
Amenities:
  - name: Bathrooms
    status: One. See the treaty
  - name: Kitchen
    status: Full, one very good pan
  - name: Window seat
    status: Yes, claimed
  - name: Heating
    status: Yes, needed in May
  - name: Bookshelf
    status: Left fuller than we found it, by accident
Resources: []
Related_Files: []
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Edinburgh three-bed flat - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Edinburgh three-bed flat - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Edinburgh three-bed flat - Photo 3.jpg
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
syl-icon: 🚿
Resources_Urls: []
created: 2025-01-12
updated: 2025-01-19
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
