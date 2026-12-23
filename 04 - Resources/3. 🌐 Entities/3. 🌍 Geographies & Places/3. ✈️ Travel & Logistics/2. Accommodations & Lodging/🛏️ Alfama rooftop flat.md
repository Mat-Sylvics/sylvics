---
type: accommodation
Status: Stayed
Type: Rented flat
Location: "[[🏙️ Lisbon|Lisbon]], Alfama, fourth floor"
Rating: "3"
Review: |-
  *A fictional flat in a real neighbourhood.* Seven nights in [[🏙️ Lisbon]] with Jonas, 17 to 24 May, for [[✈️ Lisbon and Sintra in May]].

  **Fourth floor, no lift, and a terrace that justified the stairs.** I counted them on the second day: 74, in a stairwell tiled blue to shoulder height and smelling of somebody's lunch. At the top there is one room with a bed, a kitchen the width of a corridor, and a door onto a roof with two chairs, a washing line and the river on it.

  What the flat did to the week:

  - Nobody climbs 74 stairs twice before dinner, so we went out once and stayed out, or came home once and stayed in.
  - We cooked four nights of seven. The terrace was better than most restaurants and considerably cheaper.
  - [[🎵 Gnossiennes]] most evenings, quietly, because sound carries over tiles and the neighbours have a baby.
  - The shutters work. The bells of a church I never identified do too, from seven.

  > [!note] What I would tell a friend
  > Pack as if you will carry the bag up a lighthouse, because you will.

  Booked in March: [[📌 Book the flat in Alfama]]. I hesitated for a day over the stairs, then booked it a week before my own deadline.

  **Cost for two:** 520 euros for the seven nights.

  **Would I return? Yes, and for longer.** On the last night we agreed a week is the wrong length for this city and that we need a month. The flat itself is the right size for exactly that: small enough to keep, high enough to be left alone.
Logistics:
  - fact: Dates
    value: 17 to 24 May 2025, seven nights
  - fact: Booked
    value: 16 March, paid in full
  - fact: Cost
    value: 520 euros for the week, from the holiday budget of 1,900
  - fact: Check-in
    value: After 15:00, key safe by the street door
  - fact: Check-out
    value: By 11:00; we left at 08:30 for the flight
  - fact: From the airport
    value: Metro with one change, then ten minutes uphill on foot
  - fact: Stairs
    value: 74, counted on day two
  - fact: Host
    value: Answered within the hour, never appeared, which suited everyone
Amenities:
  - name: Roof terrace
    status: Yes, two chairs and the river
  - name: Kitchen
    status: Small, two rings, one good pan
  - name: Washing machine
    status: Yes, with a line on the roof
  - name: Lift
    status: No
  - name: Wi-fi
    status: Fine; I did not test it with work
  - name: Air conditioning
    status: No, shutters and a fan
  - name: Coffee
    status: A moka pot, which Jonas took as a challenge
Resources:
  - "[[🚉 Lisbon Humberto Delgado Airport]]"
Related_Files: []
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Alfama rooftop flat - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Alfama rooftop flat - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Alfama rooftop flat - Photo 3.jpg
Header_Schema:
  - color: "#f43f5e"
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
    formula: ""
    folder: ""
    hideZero: false
    subFormula: "const f = p.Favorite === true || p.Favorite === 'true'; return f ? '<span style=\"color:#f472b6;\">♥ Favourite</span>' : '<span style=\"opacity:.35;\" title=\"Not a favourite: click to change\">♡</span>';"
    subFields:
      - key: Favorite
        label: Favourite
        type: toggle
    subTitle: Favourite
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📍
    label: Location
    key: Location
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⭐
    label: Rating
    key: Rating
    type: stars
    options: []
    formula: ""
    folder: ""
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
syl-icon: 🌇
Resources_Urls: []
created: 2025-03-16
updated: 2025-05-25
demo: true
Upcoming_Events:
  - text: One bag each, half the weight
    completed: false
  - text: Not in August. The fan was working hard in May
    completed: false
---

```sylvics-view
EntityDashboardHero
```
