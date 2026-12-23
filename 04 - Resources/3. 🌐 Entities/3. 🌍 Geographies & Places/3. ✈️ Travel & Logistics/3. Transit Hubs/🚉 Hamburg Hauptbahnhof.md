---
type: transit_hub
Status: Once
Type: Train Station
Location: '[[🏙️ Hamburg|Hamburg]], the city centre'
Review: |-
  Real station, the central one in [[🏙️ Hamburg]], opened in 1906 and among the busiest in Germany. One vast iron and glass shed over the tracks, with the platforms down in a cutting and two bridges across them; the northern bridge is a shopping gallery called the Wandelhalle.

  Arrival and departure for [[✈️ Hamburg for the Freight Tech Forum]].

  **Tuesday 7 October, mid-afternoon.** Came up the stairs from the platform into more people than I had seen in one place all year. The platforms are shared by more trains than they were built for, and everyone stands exactly where you need to walk. Found the right exit on the second attempt and walked to the hotel with one bag.

  **Thursday 9 October, late morning.** Issue 48 had gone out at 07:30 and I was pleased with myself. Twenty minutes on a crowded platform, then a seat beside a man with a cough who apologised for it, in two languages, all the way home.

  > [!note] Where the cold probably started
  > Either on that platform or in that seat. I was ill from the 11th to the 19th and signed off for three days. The station is not to blame and I blame it anyway.

  It is a handsome building. I would like to see it once without a lanyard in my pocket.
Logistics:
  - fact: From Port Vellan
    value: Train from the Central Station, booked by Halden
  - fact: Arrived
    value: 7 October, mid-afternoon
  - fact: Left
    value: 9 October, late morning
  - fact: To the hotel
    value: A short walk; ask which exit before coming up the stairs
  - fact: Platforms
    value: Down in the cutting, reached from the two bridges; allow ten minutes
  - fact: Local trains
    value: U-Bahn and S-Bahn stations under and beside the main hall
Amenities:
  - name: Wandelhalle
    status: Food and shops on the north bridge, open long hours
  - name: Coffee
    status: Plenty; bought one for the cough's neighbour, which was me
  - name: Seats
    status: Few on the platforms
  - name: Departure boards
    status: Clear, and change platform late
  - name: Pharmacy
    status: In the gallery. I walked past it, which was a mistake
Resources:
- '[[🛏️ Hamburg conference hotel]]'
Related_Files: []
Header_Schema:
- color: '#3b82f6'
  icon: 🚦
  label: How often
  key: Status
  type: select
  options:
  - Every week
  - Now and then
  - Once
  - Not yet
  - Closed
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Type
  key: Type
  type: select
  options:
  - Airport
  - Train Station
  - Tram Stop
  - Bus Terminal
  - Ferry Port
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
- color: '#3b82f6'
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
- color: '#3b82f6'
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
- color: '#3b82f6'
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
- color: '#3b82f6'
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
- color: '#3b82f6'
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
- color: '#3b82f6'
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
- color: '#3b82f6'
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
- color: '#3b82f6'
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
  hideEmpty: true
- color: '#3b82f6'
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
- color: '#3b82f6'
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
- color: '#3b82f6'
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
  notInText: true
- color: '#3b82f6'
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
Dashboard_Header_Color: "#3b82f6"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
tags:
  - transit
  - hub
sylvics-up: "[[0. Travel Masterpage]]"
Dashboard_Prefix: TRANSIT HUB
Dashboard_Prefix_Color: "#93c5fd"
syl-icon: 🤧
Resources_Urls: []
created: 2025-10-07
updated: 2025-10-19
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
