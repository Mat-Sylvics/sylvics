---
type: transit_hub
Status: Every week
Type: Tram Stop
Location: '[[🏙️ Port Vellan|Port Vellan]], Fennick, ninety metres from the door'
Review: '**Fictional.** My tram stop: line 4, **ninety metres from the street door**, which I paced once and have quoted ever since. Two platforms facing each other across the rails, a glass shelter on each, a board that counts down in minutes and lies only in snow.


  Run by [[🏢 Vellan Transit]]. The trams are cream and dark green and come every eight minutes for most of the day.


  **The 08:10 gets me to Greywater Docks for 08:34.** Twenty-four minutes, on Tuesdays, Wednesdays and Thursdays, in the months when I am not on the bike. That is a chapter of most books and exactly one newsletter paragraph typed with a thumb. I have stopped thinking of it as travel. It is the reading room with the best view of the estuary.


  Since **3 March** the line runs on past the docks to Marsh End: [[🗞️ Tram line 4 extension opens to Marsh End]]. The tram now stops outside the climbing wall, and I have lost my last excuse on a wet Saturday.


  Farid Mansour next door drives the 4. If he is in the cab he lifts one finger off the controller, which from Farid is a speech.


  **Shortcuts I know**


  - **Stand at the second shelter panel**, city-bound. The middle doors stop there, and the middle of the tram has the single seats with a ledge wide enough for a book.

  - **The 08:10 is the one.** The 08:02 is full of the school; the 08:18 gets me in for 08:42 and into stand-up with my coat on.

  - **Coming home**, sit on the right for the estuary between the docks and Old Quay. At low tide in winter there are waders on the mud by the second bridge.

  - **Saturday climbing:** the tram towards Marsh End at 10:26 gets me to the wall for 11:00 with time to tape a finger.

  - From the kitchen window I can see the countdown board if I lean. I lean.'
Logistics:
  - fact: Line
    value: "4"
  - fact: From the door
    value: Ninety metres, paced
  - fact: To Greywater Docks
    value: 24 minutes; the 08:10 arrives 08:34
  - fact: To Marsh End
    value: Since 3 March 2025, eleven minutes beyond the docks
  - fact: To the Central Station
    value: Nine minutes the other way
  - fact: Frequency
    value: Every eight minutes by day, every fifteen after 21:00
  - fact: Ticket
    value: Monthly pass, 48 euros, tapped on board
Amenities:
  - name: Shelter
    status: Glass, both sides; the city-bound one has the bench
  - name: Countdown board
    status: Yes, mostly honest
  - name: Ticket machine
    status: City-bound platform only
  - name: Bakery
    status: Fennick Bakehouse is on the way if I leave at 08:02
  - name: Bike stands
    status: Four hoops, always one free
Resources:
- '[[🏡 Flat on Lindgate Street]]'
- '[[💳 Tram pass]]'
- '[[🏋️ Chalkline Climbing]]'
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
syl-icon: 🚋
Resources_Urls: []
created: 2025-01-05
updated: 2025-03-03
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
