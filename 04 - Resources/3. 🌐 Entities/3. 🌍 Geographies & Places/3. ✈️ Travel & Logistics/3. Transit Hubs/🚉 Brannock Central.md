---
type: transit_hub
Status: Now and then
Type: Train Station
Location: '[[🏙️ Brannock|Brannock]], three hours south'
Review: '**Fictional.** The main station of [[🏙️ Brannock]], three hours south, where [[Ines Castellan]] lives. Bigger than it needs to be: a long stone front, a booking hall with a painted ceiling, six platforms of which four are used.


  The station is easy. **The connection is the thing.** You change at the junction about two hours in, and the timetable gives you **four minutes** to cross from one platform to the other. It usually makes it. *Usually* is doing work in that sentence: I have made it eleven times and missed it once, in 2023, and spent an hour in a shelter with a crossword and a man who bred whippets.


  Ines says the four minutes are a personality test and that I fail it by standing at the door from ten minutes out. She is right, and I still do it.


  - **17 August:** down and back in a day with Jonas for [[🗓️ Ines and Mateo''s engagement lunch]], eight days after the engagement. Connection made both ways. Six hours of train for three hours of lunch, and worth it.

  - Ines meets the train when her rota allows; on the 17th she was on the platform with the ring held out. When it does not, the bus to the hospital goes from stand C.


  > [!note]

  > Take the earlier train if the lunch matters. A missed connection costs an hour, and Ines''s days off do not have a spare one.'
Logistics:
  - fact: From Port Vellan
    value: About three hours from home, one change at the junction
  - fact: The change
    value: Four minutes, platform 2 to platform 3, across a footbridge
  - fact: If missed
    value: The next one is an hour later
  - fact: Fare
    value: 64 euros return on 17 August, bought the week before
  - fact: To Ines and Mateo's
    value: Fifteen minutes on foot, or she fetches me
  - fact: To the hospital
    value: Bus from stand C outside the east door
Amenities:
  - name: Coffee
    status: A good stall in the booking hall, run by two brothers
  - name: Waiting room
    status: Large, cold, magnificent ceiling
  - name: Left luggage
    status: "No"
  - name: Flower stall
    status: By the east door; bought the engagement flowers there
  - name: Toilets
    status: Platform 1
Resources:
- '[[🚉 Port Vellan Central Station]]'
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
syl-icon: ⏱️
Resources_Urls: []
created: 2025-01-19
updated: 2025-08-17
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
