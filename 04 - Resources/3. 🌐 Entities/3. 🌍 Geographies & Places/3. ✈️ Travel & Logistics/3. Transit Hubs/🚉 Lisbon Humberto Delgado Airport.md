---
type: transit_hub
Status: Once
Type: Airport
Location: '[[🏙️ Lisbon|Lisbon]], north of the centre'
Review: |-
  Real airport, inside the city of [[🏙️ Lisbon]] to the north of the centre, which is why the plane seems to come in over people's washing. Named after Humberto Delgado, an air force general and opponent of the dictatorship. Two terminals; the metro's red line starts at Terminal 1.

  My notes are from one arrival and one departure, for [[✈️ Lisbon and Sintra in May]].

  **Arriving, Saturday 17 May.** **Passport control took six minutes**: two desks open, a glance each. I had allowed forty. Bags took about twenty, and then:

  - Follow the signs for the metro, down and to the right from arrivals.
  - Buy one reloadable card each at the machines. The queue at the machines was the longest wait of the day.
  - Red line into town, one change, and we were at the foot of the hill in about forty minutes.
  - Then ten minutes uphill with bags, and then the stairs.

  **Leaving, Saturday 24 May.** Same route backwards, an hour and a half before the flight, which was enough. Security took a quarter of an hour. I finished the last chapters of *The Box* at the gate and in the air.

  > [!note]
  > A reader told me over coffee that locals call it Portela, after the district. The signs do not.
Logistics:
  - fact: Into the centre
    value: Metro red line from Terminal 1, one change for the old town
  - fact: Time to the old town
    value: About forty minutes, plus the hill
  - fact: Passport control
    value: Six minutes on a Saturday morning
  - fact: Bags on arrival
    value: About twenty minutes
  - fact: Tickets
    value: Reloadable card from the machines; keep it for the week
  - fact: Departure
    value: Allowed ninety minutes; used sixty
Amenities:
  - name: Metro station
    status: At Terminal 1, signed from arrivals
  - name: Ticket machines
    status: Several, in the metro hall; the longest queue of our day
  - name: Coffee airside
    status: Yes; one espresso and a custard tart at the gate
  - name: Seats at the gate
    status: Enough at 09:00 on a Saturday; I read standing anyway
  - name: Lounge
    status: Did not look for one
Resources:
- '[[🛏️ Alfama rooftop flat]]'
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
syl-icon: 🛬
Resources_Urls: []
created: 2025-05-17
updated: 2025-05-25
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
