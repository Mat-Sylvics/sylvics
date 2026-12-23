---
type: accommodation
Status: Stayed
Type: Guest House
Location: "[[🏙️ Bologna|Bologna]], the centre, near the two towers"
Rating: "4"
Review: '*A fictional room in a real city.* Two nights in [[🏙️ Bologna]] in October 2019, for [[✈️ Bologna long weekend]]. Filed in January 2025 from memory, so the details that survive are the ones that deserved to.


  A third-floor room in an old building in the centre, a few minutes from the two towers. A stone stair worn into a dip in the middle of each step. Tall green **shutters** that closed with an iron bar and made the room properly dark at any hour.


  **A loud street.** Scooters until one, delivery vans from six, and between them a man who whistled. I slept nine hours the first night and ten the second, straight through all of it, which that year was news.


  No complaints. I have tried to think of one for the sake of balance: the shower was a tray with a curtain, and the curtain liked us.


  > [!note] The ceiling

  > I remember the ceiling better than the bed. It had a painted border, faded, that Jonas dated from the bed without getting up and was later proved wrong about by a plaque downstairs.'
Logistics:
  - fact: Dates
    value: 11 to 13 October 2019, two nights
  - fact: Booked by
    value: Jonas, three weeks before
  - fact: Floor
    value: Third, no lift
  - fact: Breakfast
    value: None; coffee standing up at a bar on the corner
  - fact: Getting around
    value: Everything on foot from the door, mostly under porticoes
Amenities:
  - name: Shutters
    status: Yes, the best feature
  - name: Private bathroom
    status: Yes, small
  - name: Quiet
    status: No
  - name: Lift
    status: No
  - name: Heating
    status: Not needed in October
Resources: []
Related_Files: []
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Bologna room near the two towers - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Bologna room near the two towers - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/2. Accommodations & Lodging/Bologna room near the two towers - Photo 3.jpg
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
syl-icon: 🪟
Resources_Urls: []
created: 2025-01-12
updated: 2025-01-12
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
