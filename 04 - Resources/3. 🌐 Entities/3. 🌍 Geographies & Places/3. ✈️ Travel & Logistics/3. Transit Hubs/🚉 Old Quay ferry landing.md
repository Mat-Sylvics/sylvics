---
type: transit_hub
Status: Now and then
Type: Ferry Port
Location: '[[🏙️ Port Vellan|Port Vellan]], Old Quay'
Review: |-
  **Fictional.** The north-bank pontoon of the foot ferry across the [[🏞️ Vell Estuary]], at the downstream end of Old Quay below the Maritime Museum. A ramp, a floating deck that rises and falls four metres with the tide, a ticket reader on a post and a life ring nobody has ever had to throw.

  The boat itself has its own note, [[🎳 The estuary foot ferry]]. This one is the landing.

  - **Every twenty minutes**, on the hour, twenty past and twenty to.
  - **Card only since 2024.** The old man who used to take coins in a leather bag now stands on the pontoon and tells people the reader is on the left. He has said it to me nine times.
  - At low water the ramp is steep enough that Edith will not use it. At high water it is nearly flat.

  It smells of mud, diesel and the Herring House's fryer, in proportions set by the wind. On a clear day you can watch a container ship being worked on the south bank from the rail, which is the cheapest view of my industry there is.

  > [!note]
  > On the last weekend of July, the first with Edith's binoculars, I came down here and did not get on the boat. Watching it go and come back was the right amount of event.

  **On the quay:** [[🍽️ The Herring House]] for the fryer, and [[🏛️ Vellan Maritime Museum]] above the ramp.
Logistics:
  - fact: Departures
    value: Every twenty minutes from this side, first at 06:40, last at 22:20
  - fact: Crossing
    value: Twelve minutes
  - fact: Paying
    value: Card or pass on the reader, no cash since 2024
  - fact: From home
    value: Line 4 to Old Quay, then four minutes along the front
  - fact: Tide
    value: The ramp is steepest two hours either side of low water
  - fact: Bicycles
    value: Allowed, six at a time, wheeled on
Amenities:
  - name: Shelter
    status: A glass lean-to on the quay; none on the pontoon itself
  - name: Ticket reader
    status: On a post, on the left, as I have been told nine times
  - name: Bench
    status: One, facing the water, usually damp
  - name: Bike rail
    status: Along the ramp, for wheeling on
  - name: Step-free
    status: Yes, by the ramp; steep near low water
  - name: Coffee
    status: No. The Herring House hatch is two minutes away
Resources: []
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
syl-icon: ⛴️
Resources_Urls: []
created: 2025-01-19
updated: 2025-07-27
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
