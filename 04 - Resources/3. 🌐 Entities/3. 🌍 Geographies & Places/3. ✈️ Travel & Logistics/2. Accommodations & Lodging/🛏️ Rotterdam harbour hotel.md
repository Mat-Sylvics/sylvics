---
type: accommodation
Status: Stayed
Type: Hotel
Location: '[[🏙️ Rotterdam|Rotterdam]], on the quay by the Kestrel offices'
Rating: "3"
Review: |-
  *Fictional hotel, real port.* One night, 4 to 5 February, near the Kestrel offices in [[🏙️ Rotterdam]], for [[✈️ Rotterdam customer visit]]. Booked by the travel desk; Pieter de Groot was two doors down.

  The room was a room: a bed, a kettle, a carpet chosen to hide things. I did twenty minutes of bodyweight work between the bed and the wall and hit the desk chair twice.

  **The view was cranes**, and I enjoyed it more than the room. Three out of five: two for the room and one extra for the window.

  **From the window.** Sixth floor, facing the water. Four gantry cranes in a row with their booms up, lit from underneath after dark, and a barge going past so slowly that I checked it against a lamp post to be sure it was moving.

  I stood there with tea for longer than I would admit to Pieter. **Dad would have named every one**, by maker and by decade, and told me which had the bad gearbox. I can tell a ship-to-shore crane from a mobile one and that is where my inheritance stops.

  In the morning, on the walk before breakfast, the same cranes were working. A whole day of [[🔤 Dwell time]] in one glance: boxes that were moving and boxes that were not.
Logistics:
  - fact: Night
    value: Tuesday 4 February 2025
  - fact: Paid by
    value: Halden
  - fact: To the Kestrel offices
    value: Ten minutes on foot along the quay
  - fact: From Rotterdam Centraal
    value: Tram, then a short walk
  - fact: Dinner
    value: Not here; 31 euros elsewhere, the only thing on my own card
Amenities:
  - name: Harbour view
    status: Yes, sixth floor, ask for the water side
  - name: Breakfast
    status: Included, eaten fast
  - name: Kettle
    status: "Yes"
  - name: Gym
    status: No; the floor served
  - name: Desk
    status: Yes, used for Assignment 1
Resources:
- '[[🚉 Rotterdam Centraal]]'
Related_Files: []
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Rotterdam harbour hotel - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Rotterdam harbour hotel - Photo 2.jpg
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
syl-icon: 🏗️
Resources_Urls: []
created: 2025-02-04
updated: 2025-02-09
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
