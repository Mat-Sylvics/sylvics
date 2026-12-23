---
type: transit_hub
Status: Once
Type: Airport
Location: '[[🏙️ Ljubljana|Ljubljana]], Brnik, 25 kilometres north'
Review: 'Real airport, Slovenia''s main one, out in farmland near the village of Brnik, about 25 kilometres north of [[🏙️ Ljubljana]]. Named after Jože Pučnik, a dissident and politician of the independence years. The passenger terminal is new, opened in 2021, and small enough that you can see the exit from the baggage belt.


  The first thing you notice is not the airport. It is the **wall of mountains to the north**, close enough to count the ridges. I stood on the kerb looking at them until Jonas pointed out that the shuttle was leaving.


  Used twice, for [[✈️ Slovenia in late August]].


  - **Saturday 23 August, arriving.** Off the plane by steps and a short walk. **The bags took eleven minutes**, timed, because I am now a person who times this. One desk for passports, three minutes.

  - **Sunday 31 August, leaving.** Shuttle from the old town, security in under ten minutes, one café airside, the mountains again through the glass.


  It is the calmest airport I have used. That may be the size, or it may be that I had just spent five days in a lake.


  We dragged the cases over cobbles for ten minutes at 08:00 on the last morning, to the bus station for the shuttle, and the sound is still with me.'
Logistics:
  - fact: To the old town
    value: Shared shuttle from outside arrivals, about forty minutes
  - fact: Shuttle
    value: Left when it was nearly full, not to a timetable; we waited fifteen minutes
  - fact: Public bus
    value: Also runs to the city bus station; slower, cheaper, fewer per day at weekends
  - fact: Bags
    value: Eleven minutes from door to belt
  - fact: Passport control
    value: One desk, three minutes
  - fact: Leaving
    value: Allowed two hours on the Sunday; ninety minutes would have done
Amenities:
  - name: Café airside
    status: One, with the mountains through the glass
  - name: Shuttle desk
    status: Outside arrivals, a man with a clipboard
  - name: Seats
    status: Plenty; nobody was standing
  - name: View
    status: The Alps to the north, free of charge
  - name: Lounge
    status: Did not look for one
Resources:
- '[[🛏️ Ljubljana old-town apartment]]'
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
syl-icon: 🏔️
Resources_Urls: []
created: 2025-08-23
updated: 2025-08-31
demo: true
Upcoming_Events:
- text: Book the return shuttle when booking the apartment, with a pick-up near the river, not at the bus station
  completed: false
- text: 'Sit on the left side of the shuttle into town: the mountains are behind either way, the left has the fields'
  completed: false
---

```sylvics-view
EntityDashboardHero
```
