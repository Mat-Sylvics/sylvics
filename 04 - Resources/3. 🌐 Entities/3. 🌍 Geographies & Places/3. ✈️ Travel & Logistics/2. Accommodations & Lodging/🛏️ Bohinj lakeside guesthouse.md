---
type: accommodation
Status: Stayed
Type: Guest House
Location: '[[🏞️ Lake Bohinj|Lake Bohinj]], 200 metres from the water'
Rating: "5"
Review: |-
  *A fictional guesthouse beside a real lake.* Five nights at [[🏞️ Lake Bohinj]], 25 to 30 August, the middle of [[✈️ Slovenia in late August]].

  Family-run: the mother does breakfast, the son does the bookings and the bicycles, and a grandfather sits on the bench by the door and nods at everyone as if taking attendance. **Two hundred metres from the lake**, down a lane with an orchard on one side. I walked it in a towel every morning before breakfast and nobody looked twice.

  **Breakfast, since I promised myself notes:**

  - Dark bread still warm, butter, plum jam from the orchard.
  - Soft cheese, a hard cheese, cured ham, boiled eggs under a cloth.
  - Buckwheat porridge on the two cold mornings.
  - Coffee in a pot left on the table. Refilled without being asked.

  It is served from 07:30. After a swim it is the best meal of the day and I ate it like someone who had earned it, which for once I had not needed to.

  > [!note] The room to ask for
  > **First floor, lake side, the one with the wooden balcony.** We had it. Noor and Kwame Mensah had the garden room below for their four nights, which is cooler and gets the grandfather's radio from eight.

  Boots dried overnight by the boiler after the walk we turned back from. That alone is worth a star.

  **Would I return? Yes. Same room, same week.** It is the one bed in this folder I would call a favourite. Everything was within 200 metres: bed, water, bread. That is why the trip worked, and I would not improve on it by adding choices.

  I finished a novel on the jetty and swam on five mornings out of five. If I ever need to explain to myself what rested looks like, it is this note.
Logistics:
  - fact: Dates
    value: 25 to 30 August 2025, five nights
  - fact: Booked
    value: 29 June, deposit paid with the apartment's
  - fact: Getting there
    value: Direct bus from Ljubljana, about two hours, stop a short walk away
  - fact: To the water
    value: 200 metres down the lane
  - fact: Breakfast
    value: Included, 07:30 to 09:30
  - fact: Paying
    value: Balance on departure; they preferred cash, and said so in the booking
  - fact: Our room
    value: First floor, lake side, wooden balcony
Amenities:
  - name: Breakfast
    status: Yes, and the reason to book
  - name: Balcony
    status: Upstairs rooms on the lake side
  - name: Drying room
    status: By the boiler; boots dry by morning
  - name: Bicycles
    status: Two to borrow, brakes optimistic
  - name: Kitchen for guests
    status: A kettle and a fridge shelf
  - name: Wi-fi
    status: Downstairs only, which helped
  - name: Jetty
    status: Not theirs, but five minutes along the shore
Resources:
- '[[🏞️ Triglav National Park]]'
Related_Files: []
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Bohinj lakeside guesthouse - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Bohinj lakeside guesthouse - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Bohinj lakeside guesthouse - Photo 3.jpg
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
syl-icon: 🏞️
Resources_Urls: []
created: 2025-08-25
updated: 2025-09-02
demo: true
Favorite: true
Upcoming_Events:
- text: First floor, lake side, the room with the wooden balcony. Same week of August
  completed: false
---

```sylvics-view
EntityDashboardHero
```
