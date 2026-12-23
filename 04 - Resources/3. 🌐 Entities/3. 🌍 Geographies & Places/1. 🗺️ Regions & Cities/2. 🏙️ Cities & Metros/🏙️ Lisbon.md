---
type: geography
Status: Visited
Type: Capital
Country: "[[🌍 Portugal]]"
Hemisphere: Northern
Rating: "5"
Logistics:
  - {"fact": "River", "value": "Tagus, on the north bank"}
  - {"fact": "Time", "value": "One hour behind Port Vellan"}
  - {"fact": "Arrived at", "value": "Humberto Delgado Airport"}
  - {"fact": "Airport to flat", "value": "Metro, one change, then ten minutes uphill"}
  - {"fact": "Getting around", "value": "On foot. Take the hills seriously"}
  - {"fact": "Day trip", "value": "Sintra by suburban train, about forty minutes"}
Highlights:
  - highlight: Alfama before eight
    notes: Washing lines, swifts, nobody selling anything yet
  - highlight: The Cacilhas ferry
    notes: Commuters and us
  - highlight: Sunset from the terrace
    notes: With a bottle of vinho verde, quietly, because sound carries over tiles
  - highlight: The National Tile Museum
    notes: Five centuries of blue
  - highlight: Leaving the tram 28 queue
Session_Logs:
  - date: 2025-05-23
    cost: 70
    text: Last dinner. Tinned sardines bought for half the building.
  - date: 2025-05-20
    cost: 64
    text: Meals 48, tile museum 16.
  - date: 2025-05-19
    cost: 61
    text: Ferry to Cacilhas, lunch by the water.
  - date: 2025-05-17
    cost: 44
    text: Landed. Sardines within the hour.
Companions:
  - "[[Jonas Reuter]]"
Gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/2. 🏙️ Cities & Metros/Lisbon - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/2. 🏙️ Cities & Metros/Lisbon - Photo 2.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/2. 🏙️ Cities & Metros/Lisbon - Photo 3.jpg
Resources:
  - "[[📂 Lisbon in May]]"
  - "[[⭐ A month in Lisbon]]"
Related_Files: []
Header_Schema:
- color: '#10b981'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - Planning
  - Visited
  - Bucket List
  - Native
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏷️
  label: Type
  key: Type
  type: select
  options:
  - City
  - Capital
  - Metropolis
  - Town
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🌍
  label: Country
  key: Country
  type: folder_select
  options: []
  formula: ''
  folder: 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/1. 🗺️ Regions & Cities/1. 🌍 Countries & Territories
  hideZero: false
  hideEmpty: true
- color: '#e5e7eb'
  icon: ⭐
  label: Rating
  key: Rating
  type: stars
  options:
  - 1
  - 2
  - 3
  - 4
  - 5
  formula: ''
  folder: ''
  hideZero: false
  whenLabel:
    key: Status
    match: ^(Bucket List|Planning)$
    label: Want it
    icon: 💭
Dashboard_Layout:
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
  icon: ✨
  label: HIGHLIGHTS
  key: Highlights
  type: sylvics_highlights
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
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
- color: '#10b981'
  icon: 🧳
  label: LOGISTICS
  key: Logistics
  type: sylvics_logistics
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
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
  hideEmpty: true
- color: '#10b981'
  icon: 🗓️
  label: Log
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🗒️
  label: OVER TIME
  key: Session_Logs
  type: maintenance_log
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  countWord: note
  countWords: notes
  totalWord: spent
  addLabel: + ADD A NOTE
  emptyText: Nothing written yet.
  addTitle: A note
  editTitle: Edit the note
  textLabel: What happened
  costLabel: Spent
  noStretch: true
- color: '#10b981'
  icon: 👤
  label: PEOPLE
  key: Companions
  type: link_list
  folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/👤 Contacts
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  noStretch: true
- color: '#10b981'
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
- color: '#10b981'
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
- color: '#10b981'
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
  width: 50%
  hideZero: false
  allowCreate: true
  fill: true
  slimEmpty: true
  linkInto: Destinations
  linkFolder: 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels
- color: '#10b981'
  icon: 📍
  label: PLACES
  key: ''
  type: link_table
  folder: ''
  options:
  - in=04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places
  - skip=1. Travels
  - skip=Countries
  - skip=Masterpage
  - direction=in
  - column=Place:file
  - column=Kind:folder
  - column=Type:Type
  - column=Rating:Rating
  - sort=folder
  - limit=40
  - empty=No place note links here yet.
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  hideEmpty: true
  fill: true
- color: '#10b981'
  icon: 📚
  label: RESOURCES
  key: Resources
  type: resource_grid
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  fill: true
  noStretch: true
- color: '#10b981'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  hideEmpty: true
  fill: true
  groupByKind: true
- color: '#10b981'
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
Dashboard_Header_Color: "#10b981"
Strip_Emojis: true
Inherit_Blueprint: ""
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[0. Regions & Cities Masterpage]]"
sylvics-fullscreen: true
Review: |-
  Six days here in May 2025, plus one in fog up the line. The capital of [[🌍 Portugal]], built on hills on the north bank of the Tagus where the river widens before the sea.

  We stayed in Alfama, the old quarter under the castle, in the [[🛏️ Alfama rooftop flat]]: four floors, no lift, a terrace. That flat set the rhythm. Nobody climbs those stairs twice before dinner, so each day was **one long outing and one long evening**.

  - **Alfama** is a staircase with houses on it. We walked it until our calves gave out.
  - **Tram 28.** We joined the queue, looked at the queue, and left the queue. Best decision of day two.
  - **The ferry to Cacilhas.** Ten minutes across the water. I read *The Box* facing an actual container terminal and pointed at things.
  - **The tile museum**, on a hot afternoon, which is the right time.
  - Coffee on the fifth day with Beatriz Lobo, a reader who works for a ferry company and knew issue 31 better than I did.

  > [!note] On the flight home
  > I wrote [[⭐ A month in Lisbon]] before the seatbelt sign went off.

  Everything else is in [[✈️ Lisbon and Sintra in May]].

  **Still want to do**

  For the month:

  1. The **east side by the river**, which we saw only from a ferry.
  2. Ride tram 28 at seven in the morning, when it is a tram and not an attraction.
  3. A proper look at the [[🏞️ Tagus Estuary]] from the south bank.
  4. Find a table to write at. A month is long enough to have a usual one.

  Both of us came through [[🚉 Lisbon Humberto Delgado Airport]] without incident, which I record because it will not always be true.

  Would I live here? For a month, yes, without thinking. [[⭐ A month in Lisbon]] exists for that reason.
tags:
  - city
  - geography
Dashboard_Prefix: CITY
Dashboard_Prefix_Color: "#6ee7b7"
syl-icon: 🚋
Resources_Urls: []
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/City - Lisbon Banner.png]]"
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cities - Station Concourse.png
created: 2025-03-09
updated: 2025-05-25
demo: true
---

```sylvics-view
EntityDashboardHero
```
