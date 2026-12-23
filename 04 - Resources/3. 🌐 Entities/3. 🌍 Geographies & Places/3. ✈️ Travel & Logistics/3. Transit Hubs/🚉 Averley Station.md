---
type: transit_hub
Status: Now and then
Type: Train Station
Location: '[[🏙️ Averley|Averley]], twelve minutes from Weir Lane'
Review: '**Fictional.** The station at [[🏙️ Averley]], ninety minutes up the valley from Port Vellan: two platforms, a footbridge, a brick building with a canopy, and **a waiting room with a stove** that the stationmaster lights in October and lets out in April.


  My mother met every train for thirty years. Not most trains. If I said the 07:42, she was on platform 1 at 09:05 with her coat buttoned, seven minutes early, having checked the board that has four lines on it. When we were children she met Dad off the late bus the same way. This year she has met us at the door on Weir Lane instead, and I still look for her on the platform before the train has stopped.


  This year:


  - **Good Friday**, 18 April: at the door with soup on.

  - **6 June**: three days after the knee. Visiting hours with Odile Marchetti, then the surgery for the prescription.

  - **20 June**: to the gate and back with the stick, which was the day''s event.

  - **24 December**: at the door in an apron, no stick. [[✈️ Christmas in Averley]].


  The waiting room has a bench all the way round, a noticeboard for the library and the leisure centre, and the stove in the middle with a brass rail. I did homework in there waiting for the school train. It smells the same.


  **Shortcuts I know**


  - **Sit in the rear two carriages** from Port Vellan. They stop by the gate, which is the way to Weir Lane.

  - If the trains are swapped and I arrive on platform 2, the only way out is the footbridge, and it is stairs. Worth knowing with a bag, and with Mum.

  - The stove side of the waiting room bench is taken by 08:50 on a winter Saturday. The window side has the draught and the view of the river port cranes.

  - The path by the allotments cuts three minutes off the walk to Weir Lane and adds mud.'
Logistics:
  - fact: From Port Vellan
    value: Ninety minutes; the 07:42 arrives at 09:12
  - fact: Platforms
    value: 1 towards Port Vellan and the building; 2 over the footbridge
  - fact: To Weir Lane
    value: Twelve minutes on foot, downhill there and uphill back
  - fact: Last train home
    value: Late evening; took it on 27 December with seats reserved
  - fact: Tickets
    value: One machine, outside, under the canopy
  - fact: Staffed
    value: Mornings only
Amenities:
  - name: Waiting room
    status: Yes, with the stove, October to April
  - name: Coffee
    status: No. A vending machine that has outlived two operators
  - name: Toilets
    status: One, key from the office when staffed
  - name: Taxi
    status: A telephone number on a card in the window
  - name: Step-free
    status: Platform 1 only; the footbridge is stairs
Resources:
- '[[🏡 House on Weir Lane]]'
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
syl-icon: 🔥
Resources_Urls: []
created: 2025-01-05
updated: 2025-12-27
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
