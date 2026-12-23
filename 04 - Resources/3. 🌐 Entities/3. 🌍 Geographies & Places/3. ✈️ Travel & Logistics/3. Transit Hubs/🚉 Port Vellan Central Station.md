---
type: transit_hub
Status: Now and then
Type: Train Station
Location: '[[🏙️ Port Vellan|Port Vellan]], five minutes across the square from the tram'
Review: |-
  **Fictional.** The main station of [[🏙️ Port Vellan]]: twelve platforms under a patched glass roof, a clock everybody meets under, and pigeons with opinions.

  Most of my use of it is one train. **The 07:42 to [[🏙️ Averley]]** leaves from platform 9, takes ninety minutes and follows the river the whole way up the [[🏞️ Vell Valley]]. The quiet carriage is the second from the front, and it is where two issues of the newsletter were drafted this year: [[☕ Quiet carriage on the 07.42]].

  **Platform habits, all mine:**

  - Arrive at 07:30, not 07:38. The eight minutes are the difference between a table seat and a fold-down tray.
  - Stand by the third lamp on platform 9. The quiet carriage doors stop there, give or take a pigeon.
  - Buy nothing on the concourse. See below.

  **Where the good coffee is not:** anywhere inside the building. There are four kiosks and I have given each of them a fair trial and a second one out of optimism. I bring a flask from home now and feel like Caleb.

  In summer the roof of the old signal cabin beside platform 1 is a bar, [[🪩 The Signal Box]], which is the only reason I have ever been early for a train on purpose.

  The last use of the year was the 07:42 on Christmas Eve with one bag too many: [[✈️ Christmas in Averley]].

  > [!note] 12 October
  > I stood at the end of platform 4 with a temperature and waved Noor off to Copenhagen. The station has not quite been forgiven.

  **Shortcuts I know**

  - **Tram to platform 9 in four minutes:** leave the tram by the rear door, use the *west* entrance, take the underpass, not the concourse. The concourse route has the departures board, and people stop dead under it.
  - **Late for the 07:42:** the front two carriages are reachable from the stairs at the far end of the underpass. I have done it in 90 seconds with a bag and no dignity.
  - **Coming home from Averley:** sit at the back of the train. The exit to the tram stop is at the buffers.
  - **Rain:** the taxi rank side has a canopy all the way to the tram shelter. The square does not.
Logistics:
  - fact: To Averley
    value: 07:42 from platform 9, ninety minutes; then roughly hourly
  - fact: To Brannock
    value: Three hours south, one change at the junction
  - fact: To Hamburg
    value: The long-distance platforms, 1 to 3; took it on 7 October
  - fact: From home
    value: Line 4 from Lindgate Street, then five minutes across the square
  - fact: Bike parking
    value: North entrance, covered, full by 08:00
  - fact: Tickets
    value: Bought the night before; the machines by the west door queue least
  - fact: Christmas
    value: 07:42 on the 24th, last train back on the 27th, seats reserved both ways
Amenities:
  - name: Coffee
    status: Four kiosks, none recommended
  - name: Quiet waiting room
    status: Platform 1, warm, a clock that is right
  - name: Left luggage
    status: Lockers by the north entrance, card only
  - name: Bakery
    status: West door; the rye is acceptable in an emergency
  - name: Toilets
    status: Lower concourse, paid, clean
  - name: Rooftop bar
    status: The Signal Box, June to September
Resources:
- '[[🚉 Averley Station]]'
- '[[🚉 Brannock Central]]'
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
syl-icon: 🚉
Resources_Urls: []
created: 2025-01-05
updated: 2025-12-28
demo: true
Upcoming_Events: []
---

```sylvics-view
EntityDashboardHero
```
