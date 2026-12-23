---
type: transit_hub
Status: Now and then
Type: Airport
Location: '[[🏙️ Port Vellan|Port Vellan]], the mouth of the estuary'
Review: |-
  **Fictional.** The small airport out on the reclaimed land at the mouth of the estuary, **35 minutes from home** by tram and shuttle. One terminal, two piers, a view of mudflats from the gate that is better than it has any right to be.

  Small is the whole appeal. There is one security hall, and from the shuttle stop to the far gate is a nine-minute walk. I have started keeping the security times, because I used to arrive two hours early out of superstition and sit there getting cross at a sandwich.

  This year through here:

  - February, the early flight to the Netherlands with Pieter de Groot, for Kestrel.
  - May, out and back for [[✈️ Lisbon and Sintra in May]].
  - August, out and back for [[✈️ Slovenia in late August]].

  **What I have learned:** before 06:30 the queue is business travellers who have done it a hundred times, and it moves. On a Saturday in May it is families, pushchairs and one man discovering his belt. Allow accordingly.

  The airport serves [[🏙️ Port Vellan]] and not much else, which is why the shuttle is never full.

  **Security times so far**

  - **2025-02-04:** Tuesday, 05:50. Six minutes. Pieter was through before I had my laptop out.
  - **2025-05-17:** Saturday, morning flight to Lisbon. 24 minutes, the longest yet. Jonas's tracing-paper tube was unrolled and admired.
  - **2025-08-23:** Saturday, mid-morning, to Ljubljana. 19 minutes in the queue. Hiking boots had to come off.
  - **2025-08-31:** Arrivals only. Bags on the belt in twelve minutes, home by the shuttle with wet swimming things.
Logistics:
  - fact: From Lindgate Street
    value: Line 4 to the Central Station, then the airport shuttle; 35 minutes door to kerb
  - fact: Shuttle
    value: Every fifteen minutes from the stand beside the tram shelter
  - fact: My rule now
    value: At the terminal 75 minutes before a flight, 90 on a Saturday
  - fact: Shuttle stop to furthest gate
    value: Nine minutes at a walk
  - fact: Coming home
    value: The shuttle waits outside arrivals; the last connecting tram is the thing to check
  - fact: Passport control
    value: Rarely more than two desks open; never more than ten minutes for me
Amenities:
  - name: Coffee
    status: One decent bar airside, by gate 6
  - name: Water fountain
    status: After security, on the left
  - name: Seats with a view
    status: The far end of pier B, facing the mudflats
  - name: Lounge
    status: One; never been in it
  - name: Bookshop
    status: A rack of thrillers and one shelf of local history
  - name: Sockets
    status: Under every third seat, which is two too few
Resources:
- '[[Packing list, carry-on]]'
- '[[⚕️ Travel day routine]]'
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
syl-icon: 🛫
Resources_Urls: []
created: 2025-01-19
updated: 2025-08-31
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
